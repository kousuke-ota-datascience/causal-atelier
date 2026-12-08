import contextlib
import io
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from gate_authority import AuthorityError, git
from validate_agent_execution_readiness import Readiness, VERSION, checkout, main
from workflow_evidence import check_write_scope, report_path


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.git('init', '-q', '-b', 'fixture')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        self.root = 'work'
        self.base = self.root + '/10_enhance_instruction/'
        self.identity = dict(workflow_version=VERSION, repository='fixture/repo', branch='fixture', work_root=self.root, run_id='R1', gate_id='G01')
        self.write('upper/req.md', 'upper')
        self.write('src/p01.py', 'initial p01')
        self.write('src/p02.py', 'initial p02')
        self.write('src/other.py', 'other')
        self.contracts = {}
        for gate in ('G01', 'G02'):
            self.materialize(gate)
        self.source = self.commit('contracts')
        self.write('owner/decision.md', 'synthetic fixture only')
        self.decision = self.commit('decision')
        self.records = {g: self.record(g) for g in ('G01', 'G02')}
        self.save()

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.repo), *args], stderr=subprocess.DEVNULL, text=True).strip()

    def write(self, path, body):
        p = self.repo / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body)

    def commit(self, message):
        self.git('add', '-A')
        self.git('commit', '-qm', message)
        return self.head()

    def head(self):
        return self.git('rev-parse', 'HEAD')

    def materialize(self, gate):
        d = self.base + gate + '/'
        work_package = gate == 'G01'
        mode, packages, dep = ('WORK_PACKAGE', 'P01,P02', 'NONE') if work_package else ('SINGLE_EXECUTION', 'NONE', 'G01 PASS')
        six = d + '06_X.md'
        seven = d + '07_X.md'
        self.write(six, f'- Gate: {gate}\n- Contract status: DRAFT\n- Execution mode: {mode}\n- Required packages: {packages}\n- Depends on: {dep}\n- Protected inputs: upper\n- Candidate paths: src\n')
        self.write(seven, f'- Gate: {gate}\n- Protected inputs: NONE\n- Guarantee paths: src/p01.py,src/p02.py\n')
        paths = [six, seven, 'upper']
        if work_package:
            for p, dependency in [('P01', 'NONE'), ('P02', 'P01')]:
                path = d + f'06_{gate}_{p}_work.md'
                self.write(path, f'- Gate: {gate}\n- Package: {p}\n- Self-containment: MUST\n- Information isolation: MUST\n- Depends on: {dependency}\n- Protected inputs: NONE\n- Checkpoint paths: src/{p.lower()}.py\n')
                paths.append(path)
        self.contracts[gate] = paths

    def record(self, gate):
        p20 = f'work/20_implementation_reports/{gate}/Trial01/'
        p30 = f'work/30_test_report/{gate}/Trial01/'
        def grant(role, package=None, policy='NONE', allowed=None):
            return dict(role=role, trial='01', package=package, state='ACTIVE', approval_id='D', protected_sets=['S'], candidate_policy=policy, allowed_paths=allowed or [])
        grants = [grant('orchestrator'), grant('test', policy='COMPLETION_REPORT', allowed=[p30]), grant('repair', policy='COMPLETION_REPORT', allowed=['external_harness/'])]
        grants += [grant('package', 'P01', allowed=['src/p01.py', self.path('package', package='P01')]), grant('package', 'P02', allowed=['src/p02.py', self.path('package', package='P02')]), grant('assembly', allowed=[self.path('completion')])] if gate == 'G01' else [grant('single', allowed=['src/other.py', p20])]
        return dict(self.identity, gate_id=gate, schema_version=1, active_trial='01', acceptance_revoked=False,
                    approvals={'D': dict(decision='APPROVED', target_commit=self.source, decision_commit=self.decision, decision_path='owner/decision.md')},
                    protected_sets={'S': dict(approval_id='D', source_commit=self.source, paths=self.contracts[gate])}, grants=grants)

    def save(self):
        for gate, record in self.records.items():
            self.write(self.base + gate + '/05_gate_authority.json', json.dumps(record))
        return self.commit('authority')

    def path(self, kind, gate='G01', trial='01', package=None):
        return report_path(dict(self.identity, gate_id=gate, enhance_id='ENH-X'), trial, 'X', kind, package)

    def common(self, gate='G01', trial='01'):
        return f'- Run ID: R1\n- Gate: {gate}\n- Trial: {trial}\n'

    def check(self, role, gate='G01', trial='01', package=None, current=None):
        return Readiness(self.repo, current or self.head(), dict(self.identity, gate_id=gate), 'ENH-X', 'X').evaluate(role, trial, package)

    def finish_package(self, p):
        self.write(f'src/{p.lower()}.py', f'implemented {p}')
        cp = self.commit(p)
        self.write(self.path('package', package=p), self.common() + f'- Package: {p}\n- State: PACKAGE_COMPLETE\n- Implementation checkpoint SHA: {cp}\n')
        self.write(self.path('checkpoint', package=p), self.common() + f'- Package: {p}\n- Package status: PACKAGE_COMPLETE\n- Implementation checkpoint SHA: {cp}\n')
        self.commit('package report')
        return cp

    def finish_candidate(self):
        self.finish_package('P01')
        self.finish_package('P02')
        candidate = self.head()
        self.write(self.path('completion'), self.common() + f'- Status: READY_FOR_TEST\n- Fixed Trial Candidate SHA: {candidate}\n')
        self.commit('completion')
        return candidate

    def decide(self, result='PASS'):
        candidate = self.finish_candidate()
        auth = self.head()
        self.write(self.path('decision'), self.common() + f'- Gate decision: {result}\n- Fixed Trial Candidate SHA: {candidate}\n- Tested Repository State: {candidate}\n- Verification contract SHA: {self.source}\n- Authority record SHA: {auth}\n- Blocker classification: TEST_ENVIRONMENT_DEFECT\n- Trial identity handling: SAME_TRIAL\n')
        self.commit('999')
        return candidate

    def test_package_and_assembly(self):
        self.check('orchestrator')
        self.check('package', package='P01')
        with self.assertRaises(AuthorityError): self.check('package', package='P02')
        with self.assertRaises(AuthorityError): self.check('assembly')
        self.finish_package('P01')
        with self.assertRaises(AuthorityError): self.check('package', package='P01')
        self.check('package', package='P02')
        self.finish_package('P02')
        self.check('assembly')

    def test_draft_no_grant(self):
        self.records['G01']['grants'] = []
        self.save()
        with self.assertRaises(AuthorityError): self.check('package', package='P01')

    def test_checkpoint_stale(self):
        self.finish_package('P01')
        self.write('src/p01.py', 'different')
        self.commit('change checkpoint surface')
        with self.assertRaises(AuthorityError): self.check('package', package='P02')

    def test_test_candidate_and_management_update(self):
        candidate = self.finish_candidate()
        self.assertEqual(self.check('test')['candidate'], candidate)
        self.write('notes.md', 'administration')
        self.commit('report-only')
        self.assertEqual(self.check('test')['candidate'], candidate)
        with self.assertRaises(AuthorityError): self.check('assembly')
        self.write('src/other.py', 'changed')
        self.commit('candidate change')
        with self.assertRaises(AuthorityError): self.check('test')

    def test_upstream_pass_and_revoked_grant(self):
        with self.assertRaises(AuthorityError): self.check('single', gate='G02')
        self.decide()
        self.check('single', gate='G02')
        next(g for g in self.records['G01']['grants'] if g['role'] == 'test')['state'] = 'REVOKED'
        self.save()
        self.check('single', gate='G02')
        self.write('src/p01.py', 'changed guarantee')
        self.commit('change')
        with self.assertRaises(AuthorityError): self.check('single', gate='G02')

    def test_revoked_acceptance(self):
        self.decide()
        self.records['G01']['acceptance_revoked'] = True
        self.save()
        with self.assertRaises(AuthorityError): self.check('single', gate='G02')

    def test_active_trial_makes_old_pass_inapplicable(self):
        self.decide()
        self.records['G01']['active_trial'] = '02'
        self.save()
        with self.assertRaises(AuthorityError): self.check('single', gate='G02')

    def test_scientific_fail_not_upstream_pass(self):
        self.decide('FAIL')
        with self.assertRaises(AuthorityError): self.check('single', gate='G02')
        with self.assertRaises(AuthorityError): self.check('test')

    def test_repair_route(self):
        candidate = self.decide('BLOCKED')
        self.assertEqual(self.check('repair')['candidate'], candidate)
        self.assertEqual(self.check('test')['candidate'], candidate)
        grant = next(g for g in self.records['G01']['grants'] if g['role'] == 'repair')
        grant['allowed_paths'] = ['src/']
        self.save()
        with self.assertRaises(AuthorityError): self.check('repair')

    def test_scope_post_commit(self):
        start = self.head()
        grant = self.check('package', package='P01')
        self.write('src/p01.py', 'allowed')
        current = self.commit('permitted')
        self.assertEqual(check_write_scope(self.repo, start, current, grant['allowed_paths']), ['src/p01.py'])
        self.write('src/p02.py', 'outside')
        current = self.commit('disallowed')
        with self.assertRaises(AuthorityError): check_write_scope(self.repo, start, current, grant['allowed_paths'])

    def test_transient_scope_violation(self):
        start = self.head()
        grant = self.check('package', package='P01')
        self.write('src/p02.py', 'outside')
        self.commit('temporary unauthorized change')
        self.write('src/p02.py', 'initial p02')
        current = self.commit('revert unauthorized change')
        with self.assertRaises(AuthorityError): check_write_scope(self.repo, start, current, grant['allowed_paths'])

    def test_package_cannot_overwrite_other_evidence(self):
        next(g for g in self.records['G01']['grants'] if g['role'] == 'package')['allowed_paths'] = ['work/20_implementation_reports/G01/Trial01/']
        self.save()
        with self.assertRaises(AuthorityError): self.check('package', package='P01')

    def test_assembly_cannot_overwrite_package_evidence(self):
        self.finish_package('P01')
        self.finish_package('P02')
        next(g for g in self.records['G01']['grants'] if g['role'] == 'assembly')['allowed_paths'] = ['work/20_implementation_reports/G01/Trial01/']
        self.save()
        with self.assertRaises(AuthorityError): self.check('assembly')

    def test_wrong_trial_and_package(self):
        for role, trial, package in [('package', '02', 'P01'), ('package', '01', 'P99'), ('single', '01', None)]:
            with self.assertRaises(AuthorityError): self.check(role, trial=trial, package=package)

    def test_protected_write_grant_rejected(self):
        next(g for g in self.records['G01']['grants'] if g['role'] == 'package')['allowed_paths'] = ['work/10_enhance_instruction/']
        self.save()
        with self.assertRaises(AuthorityError): self.check('package', package='P01')

    def test_remediation_route(self):
        candidate = self.decide('FAIL')
        rem = self.base + 'G01/08_ENH-X_G01_02_Remediation_Instruction.md'
        self.write(rem, f'- Gate: G01\n- New Trial: 02\n- Failed Trial: 01\n- Previous Failed Candidate SHA: {candidate}\n- Remediation Mode: CONSOLIDATED\n- Execution Mode: SINGLE_EXECUTION\n- Original Gate semantic claim remains valid: YES\n- Original Acceptance Criteria remain valid: YES\n')
        source = self.commit('08 contract')
        self.write('owner/decision2.md', 'synthetic')
        decision = self.commit('decision 2')
        r = self.records['G01']
        r['active_trial'] = '02'
        r['approvals']['D2'] = dict(decision='APPROVED', target_commit=source, decision_commit=decision, decision_path='owner/decision2.md')
        r['protected_sets']['S2'] = dict(approval_id='D2', source_commit=source, paths=[rem])
        r['grants'].append(dict(role='remediation', trial='02', package=None, state='ACTIVE', approval_id='D2', protected_sets=['S','S2'], candidate_policy='NONE', allowed_paths=['src/p01.py']))
        self.save()
        self.check('remediation', trial='02')
        with self.assertRaises(AuthorityError): self.check('package', trial='02', package='P01')

    def test_science_registration_bound(self):
        candidate = self.finish_candidate()
        registration_path = 'registration.json'
        self.write(registration_path, '{"fixed": true}')
        registration = self.commit('registration')
        self.write('owner/science.md', 'synthetic permission')
        decision = self.commit('science decision')
        r = self.records['G01']
        r['approvals']['D2'] = dict(decision='APPROVED', target_commit=registration, decision_commit=decision, decision_path='owner/science.md')
        r['grants'].append(dict(role='science', trial='01', package=None, state='ACTIVE', approval_id='D2', protected_sets=['S'], candidate_policy=candidate, allowed_paths=['work/30_test_report/G01/Trial01/science/'], registration_path=registration_path, registration_commit=registration))
        self.save()
        self.check('science')
        self.write(registration_path, '{"fixed": false}')
        self.commit('changed registration')
        with self.assertRaises(AuthorityError): self.check('science')

    def test_cli_checkout_and_delta(self):
        prompt = 'work/40_operator_workflows/agent_entry_prompts/10_normal_execution_02_work_package_coding_agent_prompt.md'
        self.write(prompt, 'PROJECT_NAME=X\nENHANCE_ID=ENH-X\nENHANCE_SHORT_ID=X\nBRANCH_NAME=fixture\nREMOTE_NAME=origin\nWORK_ROOT=work\nWORK_DIR_NAME=work\nREPOSITORY=fixture/repo\nRUN_ID=R1\nWORKFLOW_VERSION=' + VERSION + '\n')
        start = self.commit('prompt')
        def local_git(repo, *args):
            if args[:2] == ('remote','get-url'): return b'https://github.com/fixture/repo.git\n'
            if args[0] == 'ls-remote': return (start + '\trefs/heads/fixture\n').encode()
            return git(repo, *args)
        argv = ['readiness', '--work-root', str(self.repo/'work'), '--mode', 'package', '--gate-id', 'G01', '--trial-no', '01', '--package-id', 'P01']
        with patch('validate_agent_execution_readiness.git', side_effect=local_git), patch('sys.argv', argv), contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(), 0)
            self.assertIn('READY_FOR_AGENT_EXECUTION', out.getvalue())
        self.write('src/p01.py', 'change')
        self.commit('change')
        with patch('validate_agent_execution_readiness.git', side_effect=local_git), patch('sys.argv', argv + ['--check-from', start]), contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(), 0)
            self.assertIn('WRITE_SCOPE_VERIFIED', out.getvalue())
        self.write('untracked', 'dirty')
        with patch('validate_agent_execution_readiness.git', side_effect=local_git), self.assertRaises(AuthorityError): checkout(self.repo, 'fixture', 'origin', 'fixture/repo', start)


if __name__ == '__main__':
    unittest.main()
