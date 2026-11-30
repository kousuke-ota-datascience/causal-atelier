"""G01 T3 supervisor. Launch inside a dedicated Linux cgroup v2 scope."""
import argparse
from collections import Counter
from math import sqrt
import ctypes
from dataclasses import dataclass
import hashlib
import importlib.metadata as metadata
import json
import os
from pathlib import Path
import platform
import signal
import subprocess
import sys
from tempfile import TemporaryFile
import time

HERE = Path(__file__).resolve().parent
CANDIDATE = "ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96"
LOCK = "2b83110e86b26b7969fbddf8f98a727370ae19f7"
ABI = "fb317b20b82d6490b5765b808de14b8847157b10698cd34683e47eba0b63f5d1"
FILE_NAMES = ("t3_protocol.py", "t3_product_attempt.py", "t3_runner.py", "t3_review_checks.py")
THREAD_VARS = ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
               "NUMEXPR_NUM_THREADS", "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS")
GIB = 1024 ** 3
SAMPLE_SECONDS = .05


class ResourceBlocked(RuntimeError):
    pass


class Interrupted(RuntimeError):
    pass


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(payload):
    return json.dumps(payload, sort_keys=True, allow_nan=False)


def process_group(gid):
    try:
        os.killpg(gid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def install_stop_handlers():
    def stop(signum, _frame):
        # A signal flag avoids interruptions between spawning a child and owning its cleanup.
        monitor.signal = signum

    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)


class CgroupMonitor:
    def __init__(self, limits=None):
        self.limits = limits or Limits()
        self.start = time.monotonic()
        self.signal = None
        self.peak_rss = 0
        self.peak_rss_one = 0
        self.scope = self._scope()
        self.initial_cpu = self._values("cpu.stat")["usage_usec"]
        self.initial_memory = self._values("memory.events")
        self.cpu_seconds = 0.
        cpus = os.sched_getaffinity(0)
        os.sched_setaffinity(0, {min(cpus)})
        # Adopt orphaned worker grandchildren on timeout/stop and reap them.
        libc = ctypes.CDLL(None, use_errno=True)
        if libc.prctl(36, 1, 0, 0, 0):  # PR_SET_CHILD_SUBREAPER
            raise ResourceBlocked("could not enable child subreaper")

    @staticmethod
    def _scope():
        try:
            line = next(line for line in Path("/proc/self/cgroup").read_text().splitlines() if line.startswith("0::"))
            scope = Path("/sys/fs/cgroup") / line[3:].lstrip("/")
            members = (scope / "cgroup.procs").read_text().split()
            isolated = members == [str(os.getpid())] and not any(p.is_dir() for p in scope.iterdir())
            if (not isolated or (scope / "memory.max").read_text().strip() != str(GIB)
                    or (scope / "memory.swap.max").read_text().strip() != "0"):
                raise ResourceBlocked("dedicated cgroup with hard 1 GiB memory and no swap is required")
            int((scope / "memory.peak").read_text())
        except (OSError, ValueError, StopIteration) as error:
            raise ResourceBlocked("cgroup resource counters are unavailable") from error
        return scope

    def _values(self, name):
        return {key: int(value) for key, value in
                (line.split() for line in (self.scope / name).read_text().splitlines())}

    def _rss(self):
        rss = []
        for pid in (self.scope / "cgroup.procs").read_text().split():
            try:
                lines = Path(f"/proc/{pid}/status").read_text().splitlines()
            except (ProcessLookupError, FileNotFoundError):
                continue
            rss.append(next((int(line.split()[1]) * 1024 for line in lines if line.startswith("VmRSS:")), 0))
        return sum(rss), max(rss, default=0)

    def sample(self, check=True):
        try:
            self.cpu_seconds = (self._values("cpu.stat")["usage_usec"] - self.initial_cpu) / 1e6
            memory = self._values("memory.events")
            rss, individual = self._rss()
            wall = time.monotonic() - self.start
            self.peak_rss = max(self.peak_rss, rss)
            self.peak_rss_one = max(self.peak_rss_one, individual)
            cgroup_peak = int((self.scope / "memory.peak").read_text())
        except (OSError, ValueError, KeyError) as error:
            raise ResourceBlocked("lost aggregate resource telemetry") from error
        result = dict(cpu_s=self.cpu_seconds, wall_s=wall, aggregate_rss_bytes=rss,
                      aggregate_rss_peak_bytes=self.peak_rss, process_rss_peak_bytes=self.peak_rss_one,
                      cgroup_memory_peak_bytes=cgroup_peak, memory_events=memory)
        if check:
            if self.signal is not None:
                raise Interrupted(f"signal {self.signal}")
            if any(memory[key] > self.initial_memory[key] for key in ("max", "oom", "oom_kill")):
                raise ResourceBlocked("cgroup memory cap reached")
            if max(rss, cgroup_peak) >= self.limits.memory:
                raise ResourceBlocked("aggregate memory cap reached")
            if wall >= self.limits.wall - self.limits.reserve:
                raise ResourceBlocked("campaign wall cap is imminent")
            if self.cpu_seconds >= self.limits.cpu - self.limits.reserve:
                raise ResourceBlocked("campaign CPU cap is imminent")
        return result

    def child(self, argv, cwd, env, timeout=15):
        """Run one cold path including generator/dispatcher/worker, owning its group."""
        self.sample()
        with TemporaryFile() as stdout, TemporaryFile() as stderr:
            started = time.monotonic()
            cpu_before = self.cpu_seconds
            proc = subprocess.Popen(argv, cwd=cwd, env=env, start_new_session=True,
                                    stdout=stdout, stderr=stderr)
            outcome = None
            try:
                while True:
                    self.sample()
                    elapsed = time.monotonic() - started
                    if elapsed >= timeout:
                        outcome = "TIMEOUT"
                        break
                    if proc.poll() is not None:
                        break
                    time.sleep(min(SAMPLE_SECONDS, timeout-elapsed))
            except (Interrupted, ResourceBlocked) as error:
                outcome = error
            finally:
                process_group(proc.pid)
                proc.wait(timeout=5)
                # Subreaper adoption is complete once killed descendants exit.
                deadline = time.monotonic() + 5
                while True:
                    try:
                        pid, _ = os.waitpid(-proc.pid, os.WNOHANG)
                    except ChildProcessError:
                        break
                    if pid == 0:
                        if time.monotonic() >= deadline:
                            raise ResourceBlocked("worker process group could not be reaped")
                        time.sleep(.01)
            stats = self.sample(check=False)
            stats.update(attempt_wall_s=time.monotonic()-started, attempt_cpu_s=self.cpu_seconds-cpu_before,
                         returncode=proc.returncode, pid=proc.pid)
            stdout.seek(0)
            stderr.seek(0)
            return outcome, stdout.read().decode(errors="replace"), stderr.read(4096).decode(errors="replace"), stats


@dataclass(frozen=True)
class Limits:
    cpu: float = 40 * 3600
    wall: float = 42 * 3600
    memory: int = GIB
    reserve: float = 15.  # Single CPU; allows time to stop/reap before either global limit.


def git(candidate, *args):
    return subprocess.check_output(["git", "-C", str(candidate), *args], text=True).strip()


def environment(candidate):
    if git(candidate, "rev-parse", "HEAD") != CANDIDATE or git(candidate, "status", "--porcelain"):
        raise RuntimeError("candidate identity or cleanliness changed")
    if git(candidate, "rev-parse", "HEAD:uv.lock") != LOCK:
        raise RuntimeError("candidate lock identity changed")
    if git(candidate, "hash-object", "uv.lock") != LOCK:
        raise RuntimeError("effective lock bytes changed")
    expected = {"numpy": "2.2.6", "scipy": "1.13.1", "causal-learn": "0.1.4.8"}
    versions = {name: metadata.version(name) for name in expected}
    if versions != expected or platform.python_version() != "3.12.16":
        raise RuntimeError(f"pinned runtime mismatch: {platform.python_version()} {versions}")
    fs = subprocess.check_output(["findmnt", "-n", "-o", "FSTYPE", "--target", str(candidate)], text=True).strip()
    cpu = next(line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
               if line.startswith("model name"))
    if fs != "ext4" or "wsl2" not in platform.release().lower() or "i5-1235U" not in cpu:
        raise RuntimeError(f"registered execution platform mismatch: {fs} {platform.release()} {cpu}")
    packages = {}
    # Hash installed file bytes, not only wheel metadata. Resolve through the actual installed wheels.
    for name in expected:
        dist = metadata.distribution(name)
        files = [p for p in dist.files if p.hash is not None and p.suffix != ".pyc"]
        records = {str(p): sha(dist.locate_file(p)) for p in sorted(files)}
        if not records:
            raise RuntimeError(f"missing effective wheel records for {name}")
        packages[name] = hashlib.sha256(dump(records).encode()).hexdigest()
    return dict(candidate=CANDIDATE, lock_git_blob=LOCK, lock_sha256=sha(candidate/"uv.lock"),
                production_src_tree=git(candidate, "rev-parse", "HEAD:src"),
                python=platform.python_version(), python_executable_sha256=sha(Path(sys.executable)),
                packages=versions, installed_wheel_content_sha256=packages,
                platform=platform.release(), fs=fs, cpu=cpu, threads={key: "1" for key in THREAD_VARS},
                blas=blas_libraries())


def blas_libraries():
    from threadpoolctl import threadpool_info

    loaded = threadpool_info()
    if not loaded or any(lib["num_threads"] != 1 for lib in loaded):
        raise RuntimeError("effective BLAS thread limit mismatch")
    return sorted([dict(internal_api=lib["internal_api"], version=lib["version"],
                        filepath_basename=Path(lib["filepath"]).name, num_threads=lib["num_threads"],
                        library_sha256=sha(Path(lib["filepath"]))) for lib in loaded],
                  key=lambda lib: lib["filepath_basename"])


def record(file, row):
    file.write(dump(row) + "\n")
    file.flush()
    os.fsync(file.fileno())


def measured_attempt(root, cell, index, monitor, candidate, env, control=None):
    from t3_protocol import failure

    dgp, ci = cell
    args = [str(root), dgp, ci, str(index)]
    path = HERE / "t3_product_attempt.py"
    if control == "timeout":
        # A synthetic hung attempt with a real grandchild for process-group cleanup.
        child_code = "import os,subprocess,sys,time; p=subprocess.Popen([sys.executable,'-c','import time; time.sleep(60)']); print(p.pid,flush=True); time.sleep(60)"
        command = [sys.executable, "-c", child_code]
    else:
        command = [sys.executable, str(path), *args, *([control] if control else [])]
    stop, stdout, stderr, stats = monitor.child(command, candidate, env, timeout=1 if control == "timeout" else 15)
    row = dict(dgp=dgp, ci=ci, replicate=index, resources=stats)
    messages = []
    if control == "timeout":
        row["control_grandchild"] = int(stdout.strip())
        if Path(f"/proc/{row['control_grandchild']}").exists():
            raise AssertionError("timeout grandchild was left behind")
    else:
        try:
            messages = [json.loads(line) for line in stdout.splitlines()]
            row.update({k: v for msg in messages for k, v in msg.items()
                        if k in {"stream_sha256", "data_sha256", "eligible"}})
        except (ValueError, AttributeError):
            messages = []
    if stop is not None or stats["returncode"] or not messages:
        status = ("TIMEOUT" if stop == "TIMEOUT" else "INTERRUPTED" if isinstance(stop, Interrupted)
                  else "RESOURCE_BLOCKED" if isinstance(stop, ResourceBlocked) else "TECHNICAL_FAILURE")
        row.update(status=status, reason=str(stop) if stop else "ATTEMPT_PROCESS_ERROR",
                   eligible=row.get("eligible"), contract_violation=False, scores=failure(dgp), stderr=stderr)
        return row, stop if isinstance(stop, Exception) else None
    outcome = messages[-1]
    if outcome.get("status") not in {"VALID_PAG", "TECHNICAL_FAILURE"} or "data_sha256" not in row:
        row.update(status="TECHNICAL_FAILURE", reason="INVALID_ATTEMPT_PROTOCOL",
                   eligible=row.get("eligible"), contract_violation=True, scores=failure(dgp))
    else:
        row.update(outcome)
    return row, None


def aggregate(path, planned, evaluate):
    from t3_protocol import METRICS, decision

    numeric = ("precision", "recall", "fpr", "perfect_precision", "exact_skeleton", "EP",
               "unsupported_tail", "unsupported_arrow", "circle_retention")
    counters = {cell: dict(attempted=0, eligible=0, eligible_unknown=0, status=Counter(),
                           reasons=Counter(), contract_violations=0, counts=Counter(),
                           values={key: Counter() for key in numeric},
                           timing=dict(wall_s=0., max_wall_s=0., cpu_s=0.)) for cell in planned}
    seen = set()
    with path.open() as file:
        for line in file:
            row = json.loads(line)
            cell = row["dgp"], row["ci"]
            index = row["replicate"]
            key = (*cell, index)
            if key in seen or cell not in planned or not 0 <= index < planned[cell]:
                raise RuntimeError(f"ledger identity error: {key}")
            seen.add(key)
            item = counters[cell]
            item["attempted"] += 1
            item["eligible"] += row["eligible"] is True
            item["eligible_unknown"] += row["eligible"] is None
            item["status"][row["status"]] += 1
            if row["reason"]:
                item["reasons"][row["reason"]] += 1
            item["contract_violations"] += row["contract_violation"]
            for metric in METRICS[cell]:
                item["counts"][metric] += row["scores"][metric]
            for metric in numeric:
                value = row["scores"][metric]
                if value is not None:
                    item["values"][metric][value] += 1
            timing = item["timing"]
            wall = row["resources"]["attempt_wall_s"]
            timing["wall_s"] += wall
            timing["max_wall_s"] = max(wall, timing["max_wall_s"])
            timing["cpu_s"] += row["resources"]["attempt_cpu_s"]
    complete = len(seen) == sum(planned.values())
    summary = {}
    for cell, n in planned.items():
        item = counters[cell]
        item["planned"] = n
        item["diagnostics"] = {metric: describe(histogram) for metric, histogram in item.pop("values").items()}
        item["counts"] = {metric: item["counts"][metric] for metric in METRICS[cell]}
        if evaluate and complete:
            item["decisions"] = {code: decision(count, n, code) for code, count in item["counts"].items()}
        summary["-".join(cell)] = item
    return summary, complete


def describe(histogram):
    n = sum(histogram.values())
    average = sum(value*count for value, count in histogram.items()) / n if n else None
    squared = sum(count*(value-average)**2 for value, count in histogram.items())
    mcse = sqrt(squared/((n-1)*n)) if n > 1 else None
    return dict(n=n, mean=average, mcse=mcse)


def identity(candidate, env, monitor):
    real = [sys.executable, str(HERE/"t3_product_attempt.py"), "probe"]
    stop, stdout, _, stats = monitor.child(real, candidate, env)
    if stop or stats["returncode"]:
        raise ResourceBlocked("cold effective FCI ABI probe failed")
    expected_module = candidate/"src/ariadne/scientific/causal_methods/discovery.py"
    expected = dict(version="0.1.4.8", abi=ABI, reason=None, module=str(expected_module))
    if json.loads(stdout) != expected:
        raise RuntimeError("actual ABI or production import location mismatch")
    return {"runner_files": {name: sha(HERE/name) for name in FILE_NAMES}, "abi": ABI,
            "environment": environment(candidate)}


def main():
    global monitor
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("smoke", "verify", "formal"))
    parser.add_argument("--candidate", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--owner-approval", type=Path)
    parser.add_argument("--control", choices=("wall", "cpu", "ram", "signal"))
    args = parser.parse_args()

    formal = args.mode == "formal"
    registered = HERE / "t3_registration.json"
    registration = None
    if formal or args.mode == "verify":
        registration = json.loads(registered.read_text())
    if formal:
        if args.owner_approval is None or args.control:
            parser.error("formal execution requires the separate Owner grant and forbids controls")
        lines = args.owner_approval.read_text().splitlines()
        if "T3_EXECUTION_AUTHORIZED" not in lines or f"T3_REGISTRATION_SHA256={sha(registered)}" not in lines:
            parser.error("Owner grant does not authorize this registration identity")
    env = os.environ.copy()
    candidate = args.candidate.resolve()
    if args.out.resolve().is_relative_to(candidate):
        parser.error("output path must be outside the fixed candidate")
    env.update({key: "1" for key in THREAD_VARS})
    env.update(PYTHONPATH=str(candidate / "src"), PYTHONDONTWRITEBYTECODE="1",
               PYTHONNOUSERSITE="1", PYTHONHASHSEED="0")
    os.environ.update({key: "1" for key in THREAD_VARS})

    limits = {"wall": Limits(wall=3, reserve=0), "cpu": Limits(cpu=.2, reserve=0),
              "ram": Limits(memory=192*1024**2)}.get(args.control)
    if registration is not None:
        if args.control:
            parser.error("registered runtime identity checks forbid control overrides")
        caps = registration["caps"]
        limits = Limits(cpu=caps["aggregate_cpu_seconds"], wall=caps["wall_seconds"],
                        memory=caps["max_ram_bytes"], reserve=caps["global_stop_reserve_seconds"])
    args.out.mkdir(parents=True, exist_ok=False)
    ledger = args.out / "attempts.jsonl"
    ledger.touch(exist_ok=False)
    try:
        monitor = CgroupMonitor(limits)
        install_stop_handlers()
        if args.control:
            return resource_control(args, candidate, env)
        from t3_protocol import CELLS, FORMAL_ROOT, SMOKE_ROOT, REPLICATES, design_audit

        design = design_audit()
        if design["pass_cutoffs"] != [4892, 531] or design["min_r"] != 5723:
            raise RuntimeError("registered statistical design mismatch")
        actual = identity(candidate, env, monitor)
        (args.out/"identity.json").write_text(dump(actual)+"\n")
        if registration is not None and registration["identity"] != actual:
            raise RuntimeError("registered runner or environment identity changed")
        if args.mode == "verify":
            result = dict(status="IDENTITY_VERIFIED", caps=registration["caps"], resource=monitor.sample())
            (args.out/"summary.json").write_text(dump(result)+"\n")
            print(dump(result))
            return 0
        root = FORMAL_ROOT if formal else SMOKE_ROOT
        # The smoke run uses one cold fit per official cell and two extra negative controls.
        planned = dict.fromkeys(CELLS, REPLICATES if formal else 1)
        if not formal:
            planned["O", "fisherz"] = 2
            planned["M", "chisq"] = 2
        blocked = None
        with ledger.open("a") as file:
            for cell, n in planned.items():
                if blocked:
                    break
                for index in range(n):
                    control = {("O", "fisherz"): "timeout", ("M", "chisq"): "ineligible"}.get(cell) if not formal and index == 1 else None
                    row, blocked = measured_attempt(root, cell, index, monitor, candidate, env, control)
                    record(file, row)
                    if blocked:
                        break
        monitor.sample()
        cells, complete = aggregate(ledger, planned, evaluate=formal)
        verdicts = [item["verdict"] for cell in cells.values() for item in cell.get("decisions", {}).values()]
        violation = any(cell["contract_violations"] for cell in cells.values())
        if blocked or not complete:
            status = "RESOURCE_BLOCKED" if isinstance(blocked, ResourceBlocked) else "BLOCKED_INCOMPLETE"
        elif not formal:
            status = "SMOKE_COMPLETE"
        elif violation or "FAIL" in verdicts:
            status = "FAIL"
        elif len(verdicts) == 33 and all(v == "PASS" for v in verdicts):
            status = "PASS"
        else:
            status = "INCONCLUSIVE"
        result = dict(status=status, complete=complete, cells=cells, design=design, resource=monitor.sample())
        (args.out/"summary.json").write_text(dump(result)+"\n")
        print(dump({key: result[key] for key in ("status", "complete", "design", "resource")}))
        return 0 if status in {"PASS", "SMOKE_COMPLETE"} else 2
    except (RuntimeError, OSError, ValueError, subprocess.SubprocessError) as error:
        status = ("RESOURCE_BLOCKED" if isinstance(error, ResourceBlocked) else
                  "BLOCKED_INCOMPLETE" if isinstance(error, Interrupted) else "BLOCKED_PREREQUISITE")
        (args.out/"stopped.json").write_text(dump(dict(status=status, reason=str(error)))+"\n")
        print(status, str(error), file=sys.stderr)
        return 2


def resource_control(args, candidate, env):
    snippets = {"cpu": "while True: pass",
                "wall": "import time; time.sleep(30)",
                "ram": "import time; a=bytearray(216*1024**2); time.sleep(30)",
                "signal": "import os,signal,time; os.kill(os.getppid(), signal.SIGTERM); time.sleep(30)"}
    # Keep one earlier row to verify that the aborted run retains its partial ledger.
    with (args.out/"attempts.jsonl").open("a") as file:
        record(file, {"synthetic_control": "retained_before_stop"})
    stop, _, _, stats = monitor.child([sys.executable, "-c", snippets[args.control]], candidate, env)
    cls = Interrupted if args.control == "signal" else ResourceBlocked
    if not isinstance(stop, cls) or stats["returncode"] != -signal.SIGKILL:
        raise RuntimeError(f"resource control did not stop correctly: {stop} {stats}")
    if Path(f"/proc/{stats['pid']}").exists():
        raise RuntimeError("worker not reaped")
    result = dict(status="BLOCKED_INCOMPLETE" if cls is Interrupted else "RESOURCE_BLOCKED",
                  reason=str(stop), reaped=True, resources=stats)
    (args.out/"stopped.json").write_text(dump(result)+"\n")
    print(dump(result))
    return 2


if __name__ == "__main__":
    sys.exit(main())
