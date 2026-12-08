"""POSIX process/ledger fixture for workflow acceptance review, NOT a science runner."""
import hashlib
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve()


def atomic(path, data):
    tmp = path.with_suffix('.tmp')
    with tmp.open('w', encoding='utf-8') as handle:
        json.dump(data, handle, sort_keys=True)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp, path)


def worker(root, registered_hash):
    """Toy fixture: fixed IDs 0..2, no statistical decision, atomic per-ID evidence."""
    import fcntl
    root = Path(root)
    with (root / 'lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return 73
        registration = (root / 'registration.json').read_bytes()
        if hashlib.sha256(registration).hexdigest() != registered_hash:
            return 74
        spec = json.loads(registration)
        if spec != {'candidate': 'fixture-only', 'attempts': 3, 'resume': 'missing-ids-only'}:
            return 74
        ledger = root / 'ledger'
        ledger.mkdir(exist_ok=True)
        ids = {int(p.stem) for p in ledger.glob('*.json')}
        if not ids <= set(range(3)):
            return 74
        for i in ids:
            expected = {'attempt': i, 'registration': registered_hash, 'result': i * i}
            if json.loads((ledger / f'{i}.json').read_text()) != expected:
                return 74
        stopped = False
        def stop(signum, frame):
            nonlocal stopped
            stopped = True
        signal.signal(signal.SIGTERM, stop)
        atomic(root / 'status.json', {'state': 'RUNNING', 'registration': registered_hash})
        for i in range(3):
            if i in ids:
                continue
            if i == 1:
                atomic(root / 'waiting.json', {'attempt': i})
                # A killed controller cannot leave this test fixture paused forever.
                deadline = time.monotonic() + 12
                while (root / 'pause').exists() and not stopped:
                    if time.monotonic() >= deadline:
                        atomic(root / 'status.json', {'state': 'FAILED', 'exit': 76, 'registration': registered_hash})
                        return 76
                    time.sleep(.02)
            if stopped:
                atomic(root / 'status.json', {'state': 'INTERRUPTED', 'exit': 75, 'registration': registered_hash})
                return 75
            # Actual subprocess: exercise nonzero exit and reap the child.
            fail = (root / 'fail').exists() and i == 1
            child = subprocess.Popen([sys.executable, '-c', f'import sys; sys.exit({int(fail) * 7})'])
            try:
                rc = child.wait(timeout=10)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()
                rc = 76
            if rc:
                atomic(root / 'status.json', {'state': 'FAILED', 'exit': rc, 'registration': registered_hash})
                return rc
            atomic(ledger / f'{i}.json', {'attempt': i, 'registration': registered_hash, 'result': i * i})
        atomic(root / 'status.json', {'state': 'COMPLETED', 'exit': 0, 'registration': registered_hash})
        return 0


def launcher(root, registered_hash):
    # Deliberately exit the controller after spawning a detached worker.
    with (Path(root) / 'worker.log').open('ab') as log:
        process = subprocess.Popen([sys.executable, str(SCRIPT), '--worker', root, registered_hash],
                                   stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True)
        atomic(Path(root) / 'pid.json', {'pid': process.pid})
    return 0


@unittest.skipUnless(os.name == 'posix', 'POSIX process and file-lock fixture')
class RunnerLifecycleTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        atomic(self.root / 'registration.json', {'candidate': 'fixture-only', 'attempts': 3, 'resume': 'missing-ids-only'})
        self.digest = hashlib.sha256((self.root / 'registration.json').read_bytes()).hexdigest()

    def command(self, mode='--worker'):
        return [sys.executable, str(SCRIPT), mode, str(self.root), self.digest]

    def wait_for(self, predicate):
        deadline = time.monotonic() + 8
        while time.monotonic() < deadline:
            if predicate():
                return
            time.sleep(.02)
        self.fail('fixture event timeout')

    def state(self):
        path = self.root / 'status.json'
        return json.loads(path.read_text()) if path.exists() else {}

    def ids(self):
        return sorted(int(p.stem) for p in (self.root / 'ledger').glob('*.json'))

    def start(self):
        with (self.root / 'worker.log').open('ab') as log:
            p = subprocess.Popen(self.command(), stdin=subprocess.DEVNULL, stdout=log,
                                 stderr=log, start_new_session=True)
        def cleanup():
            if p.poll() is None:
                p.kill()
                p.wait(timeout=5)
        self.addCleanup(cleanup)
        return p

    def test_normal_completion(self):
        result = subprocess.run(self.command(), timeout=8)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(self.state()['state'], 'COMPLETED')
        self.assertEqual(self.ids(), [0, 1, 2])

    def test_child_failure_preserves_partial_evidence(self):
        (self.root / 'fail').touch()
        result = subprocess.run(self.command(), timeout=8)
        self.assertEqual(result.returncode, 7)
        self.assertEqual(self.state()['state'], 'FAILED')
        self.assertEqual(self.ids(), [0])

    def test_controller_exit_worker_continues(self):
        (self.root / 'pause').touch()
        result = subprocess.run(self.command('--launcher'), timeout=8)
        self.assertEqual(result.returncode, 0)
        pid = json.loads((self.root / 'pid.json').read_text())['pid']
        def cleanup():
            if self.state().get('state') == 'RUNNING':
                try: os.killpg(pid, signal.SIGKILL)
                except ProcessLookupError: pass
        self.addCleanup(cleanup)
        self.wait_for(lambda: (self.root / 'waiting.json').exists())
        self.assertEqual(self.state()['state'], 'RUNNING')
        self.assertEqual(self.ids(), [0])
        # The controller already exited, but the worker still owns the lock.
        self.assertEqual(subprocess.run(self.command(), timeout=8).returncode, 73)
        (self.root / 'pause').unlink()
        self.wait_for(lambda: self.state().get('state') == 'COMPLETED')
        self.assertEqual(self.ids(), [0, 1, 2])

    def test_sigterm_and_resume_missing_ids(self):
        (self.root / 'pause').touch()
        p = self.start()
        self.wait_for(lambda: (self.root / 'waiting.json').exists())
        first = (self.root / 'ledger/0.json').stat().st_mtime_ns
        p.terminate()
        self.assertEqual(p.wait(timeout=8), 75)
        self.assertEqual(self.state()['state'], 'INTERRUPTED')
        self.assertEqual(self.ids(), [0])
        (self.root / 'pause').unlink()
        self.assertEqual(subprocess.run(self.command(), timeout=8).returncode, 0)
        self.assertEqual(self.ids(), [0, 1, 2])
        self.assertEqual((self.root / 'ledger/0.json').stat().st_mtime_ns, first)

    def test_abrupt_exit_does_not_imply_completion(self):
        (self.root / 'pause').touch()
        p = self.start()
        self.wait_for(lambda: (self.root / 'waiting.json').exists())
        p.kill()
        self.assertEqual(p.wait(timeout=8), -signal.SIGKILL)
        self.assertEqual(self.state()['state'], 'RUNNING')  # stale, not success
        self.assertEqual(self.ids(), [0])
        (self.root / 'pause').unlink()
        self.assertEqual(subprocess.run(self.command(), timeout=8).returncode, 0)
        self.assertEqual(self.ids(), [0, 1, 2])

    def test_pause_watchdog_fails_without_controller(self):
        (self.root / 'pause').touch()
        p = self.start()
        self.wait_for(lambda: (self.root / 'waiting.json').exists())
        self.assertEqual(p.wait(timeout=16), 76)
        self.assertEqual(self.state()['state'], 'FAILED')
        self.assertEqual(self.ids(), [0])

    def test_registration_or_ledger_mismatch_blocks_resume(self):
        (self.root / 'fail').touch()
        self.assertEqual(subprocess.run(self.command(), timeout=8).returncode, 7)
        raw = (self.root / 'registration.json').read_bytes()
        atomic(self.root / 'registration.json', {'candidate': 'different'})
        self.assertEqual(subprocess.run(self.command(), timeout=8).returncode, 74)
        (self.root / 'registration.json').write_bytes(raw)
        atomic(self.root / 'ledger/0.json', {'attempt': 0, 'registration': 'wrong', 'result': 0})
        self.assertEqual(subprocess.run(self.command(), timeout=8).returncode, 74)
        self.assertEqual(self.ids(), [0])


if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] in {'--worker', '--launcher'}:
        sys.exit((worker if sys.argv[1] == '--worker' else launcher)(sys.argv[2], sys.argv[3]))
    unittest.main()
