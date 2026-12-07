import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from gate_authority import AuthorityError, validate_authority


class AuthorityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.git('init', '-q')
        self.git('config', 'user.name', 'Fixture Owner')
        self.git('config', 'user.email', 'fixture@example.invalid')
        self.identity = dict(workflow_version='candidate', repository='fixture/repo', branch='fixture', work_root='work', run_id='run-1', gate_id='G01')
        self.base = 'work/10_enhance_instruction/G01/'
        self.path = self.base + '05_gate_authority.json'
        self.required = [self.base + '06.md', self.base + '07.md', 'upper']
        self.write(self.required[0], 'Contract status: DRAFT\n')
        self.write(self.required[1], 'independent acceptance\n')
        self.write('upper/rules.md', 'protected\n')
        source = self.commit('contract')
        self.write('owner/decision.md', 'synthetic approval fixture only\n')
        decision = self.commit('decision')
        self.record = dict(schema_version=1, **self.identity,
            approvals={'D1': dict(decision='APPROVED', target_commit=source, decision_commit=decision, decision_path='owner/decision.md')},
            protected_sets={'S1': dict(approval_id='D1', source_commit=source, paths=self.required)},
            grants=[dict(role='package', trial='01', package='P01', state='ACTIVE', approval_id='D1', protected_sets=['S1'], candidate_policy='NONE', allowed_paths=['src/'])])
        self.save()

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.repo), *args], stderr=subprocess.DEVNULL, text=True).strip()

    def write(self, path, text):
        p = self.repo / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def commit(self, message):
        self.git('add', '-A')
        self.git('commit', '-qm', message)
        return self.git('rev-parse', 'HEAD')

    def save(self):
        self.write(self.path, json.dumps(self.record))
        return self.commit('authority')

    def check(self, **kwargs):
        args = dict(current=self.git('rev-parse', 'HEAD'), record_path=self.path, identity=self.identity, role='package', trial='01', package='P01', required_paths=self.required)
        args.update(kwargs)
        return validate_authority(self.repo, **args)

    def test_draft_valid_grant_and_report_only(self):
        self.assertEqual(self.check()['approval_id'], 'D1')
        self.write('reports/status.md', 'evidence')
        self.commit('report')
        self.assertEqual(self.check()['approval_id'], 'D1')

    def test_frozen_display_without_grant(self):
        self.write(self.required[0], 'Contract status: FROZEN\n')
        self.record['grants'] = []
        self.save()
        with self.assertRaises(AuthorityError): self.check()

    def test_protected_change(self):
        self.write(self.required[1], 'changed threshold')
        self.commit('changed contract')
        with self.assertRaises(AuthorityError): self.check()

    def test_new_file_in_protected_tree(self):
        self.write('upper/extra.md', 'new')
        self.commit('changed tree')
        with self.assertRaises(AuthorityError): self.check()

    def test_wrong_trial_run_and_package(self):
        for args in ({'trial':'02'}, {'trial':'00'}, {'package':'P02'}, {'identity':dict(self.identity, run_id='old-run')}):
            with self.subTest(args=args), self.assertRaises(AuthorityError): self.check(**args)

    def test_duplicate_grant(self):
        self.record['grants'].append(dict(self.record['grants'][0]))
        self.save()
        with self.assertRaises(AuthorityError): self.check()

    def test_uncovered_dependency(self):
        self.write('other.md', 'dependency')
        self.commit('other')
        with self.assertRaises(AuthorityError): self.check(required_paths=self.required + ['other.md'])

    def test_revoked(self):
        self.record['grants'][0]['state'] = 'REVOKED'
        self.save()
        with self.assertRaises(AuthorityError): self.check()

    def test_exact_candidate(self):
        candidate = self.git('rev-parse', 'HEAD')
        self.record['grants'].append(dict(self.record['grants'][0], role='test', package=None, candidate_policy=candidate, allowed_paths=[]))
        self.save()
        self.assertEqual(self.check(role='test', package=None, candidate=candidate)['candidate'], candidate)
        with self.assertRaises(AuthorityError): self.check(role='test', package=None, candidate=self.git('rev-parse','HEAD'))


if __name__ == '__main__':
    unittest.main()
