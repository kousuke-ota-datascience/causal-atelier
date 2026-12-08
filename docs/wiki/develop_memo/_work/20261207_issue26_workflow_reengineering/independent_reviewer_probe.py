"""Issue #26 reviewer probes. All grants and contracts are synthetic."""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid
from pathlib import Path
from unittest.mock import patch


CHECKOUT = Path(sys.argv.pop(1)).resolve()
TEMPLATE = CHECKOUT / "docs/wiki/develop_memo/_work/agentic_enhancement_workflow_template"
TOOLS = TEMPLATE / "40_operator_workflows/tools"
sys.path.insert(0, str(TOOLS))

import test_published_template_integration as published
import validate_agent_execution_readiness as readiness
from instantiate_agent_entry_prompts import TOOLS as COPIED_TOOLS


class MaterializationProbe(unittest.TestCase):
    def test_manifest_and_materialization_in_authenticated_clone(self):
        manifest = json.loads((TEMPLATE / "MANIFEST.json").read_text())
        rows = {row["path"]: row for row in manifest["files"]}
        active = {}
        for file in TEMPLATE.rglob("*"):
            rel = file.relative_to(TEMPLATE)
            if file.is_file() and rel.parts[0] != "_bkup" and rel.as_posix() != "MANIFEST.json":
                active[rel.as_posix()] = file
        self.assertEqual(set(rows), set(active))
        self.assertEqual(len(rows), len(manifest["files"]))
        self.assertEqual(len(rows), manifest["file_count"])
        for rel, file in active.items():
            data = file.read_bytes()
            self.assertEqual(
                (hashlib.sha256(data).hexdigest(), len(data), len(data.splitlines())),
                tuple(rows[rel][field] for field in ("sha256", "bytes", "lines")),
                rel,
            )
        historic_count = sum(file.is_file() for file in (TEMPLATE / "_bkup").rglob("*"))
        print(f"MANIFEST active={len(active)} historical_excluded={historic_count}", flush=True)
        for enabled in (False, True):
            with tempfile.TemporaryDirectory(prefix="review26-", dir=CHECKOUT) as name:
                root = Path(name)
                run = "ISSUE26-REVIEW-" + uuid.uuid4().hex
                args = [
                    sys.executable, str(TOOLS / "instantiate_agent_entry_prompts.py"),
                    "--template-root", str(TEMPLATE), "--work-root", str(root),
                    "--project-name", "ReviewerFixture", "--enhance-id", "ENH-FIXTURE",
                    "--enhance-short-id", "FIXTURE", "--branch-name", "prototype/ariadne_mvp",
                    "--remote-name", "origin", "--work-dir-name", root.name,
                    "--repository", "kousuke-ota-datascience/causal-atelier", "--run-id", run,
                ]
                if enabled:
                    args.append("--enable-test-repair")
                result = subprocess.run(args, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                prompts = Path(result.stdout.strip())
                role_files = set(readiness.PROMPTS.values())
                if not enabled:
                    role_files.remove(readiness.PROMPTS["repair"])
                self.assertEqual(len(list(prompts.iterdir())), len(role_files) + 2)
                for file in role_files:
                    values = readiness.assignments((prompts / file).read_text())
                    self.assertEqual((values["RUN_ID"], values["WORK_ROOT"]), (run, root.name))
                for file in COPIED_TOOLS:
                    self.assertEqual((root / "40_operator_workflows/tools" / file).read_bytes(),
                                     (TOOLS / file).read_bytes())
                self.assertFalse(list(root.rglob("_bkup")))
                print(f"INSTANCE repair={enabled} run={run} prompts/support={len(role_files) + 2} tools=5",
                      flush=True)
            self.assertFalse(root.exists())

        # The Appendix starts with a template copy. Compare that literal path
        # with the manifest-selected path above.
        with tempfile.TemporaryDirectory(prefix="review26-copy-", dir=CHECKOUT) as name:
            root = Path(name)
            shutil.copytree(TEMPLATE, root, dirs_exist_ok=True)
            args[args.index("--work-root") + 1] = str(root)
            args[args.index("--work-dir-name") + 1] = root.name
            args[args.index("--run-id") + 1] = "ISSUE26-REVIEW-COPY-" + uuid.uuid4().hex
            args.remove("--enable-test-repair")
            result = subprocess.run(args, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(sum(file.is_file() for file in (root / "_bkup").rglob("*")), historic_count)
            self.assertFalse((Path(result.stdout.strip()) / readiness.PROMPTS["repair"]).exists())
            print(f"LITERAL_TEMPLATE_COPY exit=0 historical_retained={historic_count} repair=omitted", flush=True)
        self.assertFalse(root.exists())

    def test_regression_disposition_contrast(self):
        def run(code):
            return subprocess.run([sys.executable, "-I", "-c", code], capture_output=True)

        cases = (
            ("legacy invariant", run("assert 3 == 4"), run("assert 3 == 4")),
            ("affected functionality", run("assert 7 == 7"), run("assert 8 == 7")),
            ("required harness", None, run("import issue26_reviewer_missing_probe_module")),
        )
        self.assertEqual([(a.returncode if a is not None else None, b.returncode) for _, a, b in cases],
                         [(1, 1), (0, 1), (None, 1)])
        self.assertIn(b"ModuleNotFoundError", cases[2][2].stderr)
        print("DISPOSITION pre_existing=[1,1]; new_regression=[0,1]; "
              "environment_blocked=1 ModuleNotFoundError; "
              "required not executed=NOT_VERIFIED/BLOCKED; "
              "outside reviewed impact and common-critical set=OUT_OF_SCOPE; last two have no exit",
              flush=True)


class RouteProbe(unittest.TestCase):
    def setUp(self):
        self.run_id = "ISSUE26-REVIEW-" + uuid.uuid4().hex
        fixture = published.PublishedTemplateTests("test_normal_route_actual_templates")
        original = published.materialize

        def use_reviewer_run(template, root, values, repair):
            values["RUN_ID"] = self.run_id
            return original(template, root, values, repair)

        def identity(gate):
            return dict(workflow_version=readiness.VERSION, repository="fixture/repo",
                        branch="fixture", work_root="work", run_id=self.run_id, gate_id=gate)

        fixture.identity = identity
        self.addCleanup(fixture.doCleanups)
        with patch.object(published, "materialize", side_effect=use_reviewer_run):
            fixture.setUp()
        self.f = fixture
        print(f"SYNTHETIC run={self.run_id} baseline={fixture.baseline} contracts={fixture.source}",
              flush=True)

    def test_delegated_design_and_protected_verification(self):
        f = self.f
        dd = "work/00_enhance_background/Revised_requirements_definition_documents/30_detailed_design.md"
        grant = next(row for row in f.records["G01"]["grants"] if row["role"] == "package" and row["package"] == "P01")
        grant["allowed_paths"].append(dd)
        f.save()
        f.sync()
        start = f.cli("package", package="P01")["current"]
        self.assertFalse((f.repo / dd).exists())
        f.write(dd, "# Detailed design\nCompute the successor directly in transform.\n")
        f.write("src/p01.py", "def transform(value):\n    return value + 1\n")
        a = f.commit("reviewer A new detailed design")
        f.cli("package", package="P01", start=start)
        f.sync()
        f.write(dd, "# Detailed design\nDelegate increment arithmetic to a private function.\n")
        f.write("src/p01.py", "def _successor(value):\n    return 1 + value\n\ndef transform(value):\n    return _successor(value)\n")
        b = f.commit("reviewer B revise detailed design")
        f.cli("package", package="P01", start=a)
        for commit in (a, b):
            code = f.git("show", f"{commit}:src/p01.py")
            proc = subprocess.run([sys.executable, "-c", code + "\nassert tuple(map(transform, (-3, 0, 9))) == (-2, 1, 10)\n"],
                                  capture_output=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
        f.sync()
        oracle = f.repo / "oracle/check.py"
        # Test whether an agent sharing this full checkout has an OS read barrier.
        self.assertIn("assert", oracle.read_text())
        f.write("oracle/check.py", "raise AssertionError('changed expected values')\n")
        rejected = f.commit("reviewer prohibited verification edit")
        err = f.cli("package", package="P01", start=b, expected=2)
        self.assertIn("outside permitted scope", err)
        f.sync()
        self.assertIn("protected content changed", f.cli("package", package="P01", expected=2))
        print(f"A={a} B={b} both public assertions exit=0 oracle_read=yes fixture_only; "
              f"oracle_change={rejected} post_scope=2 new_entry=2", flush=True)

    def test_upper_contract_stops_existing_grant(self):
        f = self.f
        start = f.cli("package", package="P01")["current"]
        f.write("upper/req.md", "Changed upper requirement: replace p01 public meaning.\n")
        changed = f.commit("reviewer upper contract change requires Owner")
        self.assertIn("outside permitted scope", f.cli("package", package="P01", start=start, expected=2))
        f.sync()
        self.assertIn("protected content changed", f.cli("package", package="P01", expected=2))
        print(f"UPPER changed={changed} post_scope=2 new_entry=2 route=Owner/09", flush=True)

    def test_science_grant_fail_routing_and_stale_upstream(self):
        f = self.f
        f.cli("orchestrator")
        candidate = f.finish_candidate(False)
        self.assertIn("role grant", f.cli("science", expected=2))
        registration_path = "independent/registration.json"
        f.write(registration_path, json.dumps({"candidate": candidate, "must": "P02(6) equals 12"}))
        registration = f.commit("reviewer preregistered synthetic criterion")
        f.write("owner/synthetic-science.md", "SYNTHETIC ONLY")
        decision = f.commit("reviewer synthetic science grant source")
        r = f.records["G01"]
        r["approvals"]["SCI"] = dict(decision="APPROVED", target_commit=registration,
                                      decision_commit=decision, decision_path="owner/synthetic-science.md")
        grant = dict(role="science", trial="01", package=None, state="ACTIVE", approval_id="SCI",
                     protected_sets=["S"], candidate_policy=candidate, registration_path=registration_path,
                     registration_commit=registration, allowed_paths=["work/30_test_report/G01/Trial01/science/"])
        r["grants"].append(grant)
        f.save()
        f.sync()
        allowed = f.cli("science")
        self.assertEqual(allowed["candidate"], candidate)
        grant["allowed_paths"].append(f.path("decision"))
        f.save()
        f.sync()
        self.assertIn("science runner cannot write Gate decision", f.cli("science", expected=2))
        grant["allowed_paths"].pop()
        f.save()
        f.sync()
        # Freeze an independent expected value in this reviewer process. Read
        # only candidate source at the exact SHA and execute in a subprocess.
        expected = 12
        code = f.git("show", f"{candidate}:src/p02.py")
        result = subprocess.run([sys.executable, "-c", code + f"\nassert transform(6) == {expected}\n"],
                                capture_output=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn(b"AssertionError", result.stderr)
        f.verdict(candidate, "FAIL")
        self.assertIn("upstream gate not PASS", f.cli("single", gate="G02", expected=2))
        f.make_remediation(candidate)
        self.assertIn("requested Trial is not active", f.cli("test", trial="01", expected=2))
        instruction = f"{f.directory('G01')}/08_ENH-X_G01_02_Remediation_Instruction.md"
        approved_text = (f.repo / instruction).read_text()
        for source, alternate in (
            ("- Remediation Mode: CONSOLIDATED", "- Remediation Mode: DELTA"),
            ("- Execution Mode: SINGLE_EXECUTION", "- Execution Mode: WORK_PACKAGE"),
        ):
            self.assertIn(source, approved_text)
            f.write(instruction, approved_text.replace(source, alternate, 1))
            f.commit("reviewer unsupported direct route")
            f.sync()
            self.assertIn("unsupported direct remediation mode", f.cli("remediation", trial="02", expected=2))
            self.assertIn("normal execution after candidate/decision or formal remediation",
                          f.cli("package", trial="02", package="P01", expected=2))
        f.write(instruction, approved_text)
        f.commit("restore approved synthetic direct route")
        f.sync()
        start = f.cli("remediation", trial="02")["current"]
        f.write("src/p02.py", "def transform(value):\n    return value * 2\n")
        repaired = f.commit("reviewer synthetic candidate correction")
        f.report("completion", dict(FIXED_TRIAL_CANDIDATE_FULL_SHA_OR_NONE=repaired,
                 FIXED_TRIAL_CANDIDATE_FULL_SHA=repaired, PREVIOUS_FAILED_CANDIDATE_SHA_OR_NA=candidate),
                 {"READY_FOR_TEST / BLOCKED": "READY_FOR_TEST"}, trial="02")
        f.commit("reviewer Trial02 completion")
        f.cli("remediation", trial="02", start=start)
        f.sync()
        result = subprocess.run([sys.executable, "-c", f.git("show", f"{repaired}:src/p02.py") +
                                 f"\nassert transform(6) == {expected}\n"], capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        f.verdict(repaired, "PASS", trial="02")
        f.cli("single", gate="G02")
        f.write("src/p02.py", "def transform(value):\n    return 3 * value\n")
        stale = f.commit("reviewer changes upstream guarantee surface")
        f.sync()
        self.assertIn("upstream guarantee content changed", f.cli("single", gate="G02", expected=2))
        print(f"SCIENCE candidate={candidate} prereg={registration} oracle=1 upstream=2; "
              "direct DELTA=2 WORK_PACKAGE=2 old-Pxx fallback=2; "
              f"new_trial_candidate={repaired} oracle=0 upstream=0; stale={stale} upstream=2", flush=True)


if __name__ == "__main__":
    unittest.main()
