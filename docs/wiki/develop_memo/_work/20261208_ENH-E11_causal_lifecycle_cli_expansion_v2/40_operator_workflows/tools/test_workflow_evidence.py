import subprocess
import tempfile
import unittest
from pathlib import Path

from gate_authority import AuthorityError
from workflow_evidence import (check_guarantee_identity, check_write_scope,
                               completion_candidate, decision_candidate,
                               package_checkpoint, report_path)


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.git('init', '-q')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        self.identity = dict(run_id='R1', gate_id='G01', work_root='work', enhance_id='ENH-X')
        self.verification = 'work/10_enhance_instruction/G01/07.md'
        self.write(self.verification, 'acceptance')
        self.write('src/feature.py', 'code')
        self.candidate = self.commit('candidate')
        self.common = '- Run ID: R1\n- Gate: G01\n- Trial: 01\n'
        self.completion = self.path('completion')
        self.decision = self.path('decision')
        self.status = self.path('package', 'P01')
        self.write(self.completion, self.common + f'- Status: READY_FOR_TEST\n- Fixed Trial Candidate SHA: {self.candidate}\n')
        self.write(self.decision, self.common + f'- Gate decision: PASS\n- Fixed Trial Candidate SHA: {self.candidate}\n- Tested Repository State: {self.candidate}\n- Verification contract SHA: {self.candidate}\n')
        self.write(self.status, self.common + f'- Package: P01\n- State: PACKAGE_COMPLETE\n- Implementation checkpoint SHA: {self.candidate}\n')
        self.write(self.path('checkpoint', 'P01'), self.common + f'- Package: P01\n- Package status: PACKAGE_COMPLETE\n- Implementation checkpoint SHA: {self.candidate}\n')
        self.commit('reports')

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.repo), *args], stderr=subprocess.DEVNULL, text=True).strip()

    def write(self, path, body):
        p = self.repo / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body)

    def commit(self, message):
        self.git('add', '-A')
        self.git('commit', '-qm', message)
        return self.git('rev-parse', 'HEAD')

    def path(self, kind, package=None):
        return report_path(self.identity, '01', 'X', kind, package)

    def args(self):
        return self.repo, self.git('rev-parse', 'HEAD'), self.identity, '01', 'X'

    def test_canonical_reports(self):
        self.assertEqual(completion_candidate(*self.args()), self.candidate)
        self.assertEqual(package_checkpoint(*self.args(), 'P01'), self.candidate)
        self.assertEqual(decision_candidate(*self.args(), self.verification), self.candidate)

    def test_wrong_run(self):
        self.write(self.completion, (self.repo / self.completion).read_text().replace('R1', 'R0'))
        self.commit('wrong run')
        with self.assertRaises(AuthorityError): completion_candidate(*self.args())

    def test_duplicate_header(self):
        self.write(self.status, (self.repo / self.status).read_text() + '- State: PACKAGE_COMPLETE\n')
        self.commit('duplicate')
        with self.assertRaises(AuthorityError): package_checkpoint(*self.args(), 'P01')

    def test_stale_pass_contract(self):
        self.write(self.verification, 'changed')
        self.commit('amendment')
        with self.assertRaises(AuthorityError): decision_candidate(*self.args(), self.verification)

    def test_stale_pass_candidate(self):
        old = self.git('rev-parse', 'HEAD')
        self.write(self.completion, (self.repo / self.completion).read_text().replace(self.candidate, old))
        self.commit('different candidate')
        with self.assertRaises(AuthorityError): decision_candidate(*self.args(), self.verification)

    def test_write_scope_and_guarantee(self):
        report_commit = self.git('rev-parse', 'HEAD')
        self.assertEqual(len(check_write_scope(self.repo, self.candidate, report_commit, ['work/20_implementation_reports/', 'work/30_test_report/'])), 4)
        check_guarantee_identity(self.repo, self.candidate, report_commit, ['src'])
        self.write('src/feature.py', 'modified')
        current = self.commit('source change')
        with self.assertRaises(AuthorityError): check_write_scope(self.repo, report_commit, current, ['docs/'])
        with self.assertRaises(AuthorityError): check_guarantee_identity(self.repo, self.candidate, current, ['src'])


if __name__ == '__main__':
    unittest.main()
