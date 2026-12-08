"""Exercise the actual template with disposable Git repos and synthetic decisions.

The network boundary alone is replaced by a real local bare remote. No actual
Owner authorization, external remote access or independent product verdict.
"""
import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from gate_authority import AuthorityError, git
from instantiate_agent_entry_prompts import TOOLS, materialize
import validate_agent_execution_readiness as readiness
from workflow_evidence import report_path

TEMPLATE = Path(__file__).resolve().parents[2]
GATE_TEMPLATE = TEMPLATE / '10_enhance_instruction/{{GATE_ID}}'
SIX = '06_{{PROJECT_NAME}}_{{ENHANCE_ID}}_{{GATE_ID}}_implementation_instruction.md'
PXX = '06_{{GATE_ID}}_{{PACKAGE_ID}}_{{PACKAGE_SLUG}}.md'
SEVEN = '07_{{PROJECT_NAME}}_{{ENHANCE_ID}}_{{GATE_ID}}_test_instruction.md'
EIGHT = '08_{{ENHANCE_ID}}_{{GATE_ID}}_{{TRIAL_NO}}_Remediation_Instruction.md'


class PublishedTemplateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.repo = self.base / 'checkout'
        self.remote = self.base / 'remote.git'
        self.repo.mkdir()
        self.git('init', '-q', '-b', 'fixture')
        self.git('config', 'user.name', 'Synthetic fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        self.git('remote', 'add', 'origin', 'https://github.com/fixture/repo.git')
        subprocess.run(['git', 'init', '-q', '--bare', str(self.remote)], check=True)
        self.root = self.repo / 'work'
        self.root.mkdir()
        self.values = dict(PROJECT_NAME='Fixture', ENHANCE_ID='ENH-X', ENHANCE_SHORT_ID='X',
                           BRANCH_NAME='fixture', REMOTE_NAME='origin', WORK_ROOT='work', WORK_DIR_NAME='work',
                           REPOSITORY='fixture/repo', RUN_ID='FIXTURE-RUN', WORKFLOW_VERSION=readiness.VERSION)
        self.prompts = materialize(TEMPLATE, self.root, self.values, True)
        self.write('.gitignore', '__pycache__/\n*.pyc\n')
        self.write('upper/req.md', 'Synthetic fixed contract: p01(x)=x+1; p02(x)=2*x.')
        self.write('src/p01.py', 'def transform(x): return x\n')
        self.write('src/p02.py', 'def transform(x): return x\n')
        self.write('other/downstream.py', 'def transform(x): return x\n')
        self.write('oracle/check.py', 'from src import p01,p02\nassert p01.transform(2)==3\nassert p02.transform(2)==4\n')
        self.baseline = self.commit('synthetic baseline')
        self.contracts = {}
        for gate in ('G01', 'G02'):
            self.make_contracts(gate)
        self.source = self.commit('actual materialized contract templates')
        self.write('owner/decision.md', 'SYNTHETIC FIXTURE ONLY; not Owner approval')
        self.decision = self.commit('synthetic decision')
        self.records = {g: self.make_record(g) for g in ('G01','G02')}
        self.save()
        self.sync()

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.repo), *args], text=True, stderr=subprocess.PIPE).strip()

    def head(self):
        return self.git('rev-parse', 'HEAD')

    def write(self, path, body):
        dest = self.repo / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(body, encoding='utf-8')

    def commit(self, message):
        self.git('add', '-A')
        self.git('commit', '-qm', message)
        return self.head()

    def sync(self):
        self.git('push', '-q', str(self.remote), 'fixture:fixture')

    def fill(self, source, values=None, choices=None):
        text = source.read_text(encoding='utf-8')
        data = dict(self.values, **(values or {}))
        # This fills every unused narrative field with an explicitly synthetic marker.
        # It tests schema/materialization, not authoring quality of a real contract.
        text = re.sub(r'\{\{([A-Z0-9_]+)\}\}', lambda m: data.get(m[1], 'FIXTURE_ONLY'), text)
        for old, new in (choices or {}).items():
            self.assertIn(old, text)
            text = text.replace(old, new)
        self.assertNotIn('{{', text)
        return text

    def identity(self, gate):
        return dict(workflow_version=readiness.VERSION, repository='fixture/repo', branch='fixture',
                    work_root='work', run_id='FIXTURE-RUN', gate_id=gate)

    def path(self, kind, gate='G01', trial='01', package=None):
        return report_path(dict(self.identity(gate), enhance_id='ENH-X'), trial, 'X', kind, package)

    def directory(self, gate):
        return f'work/10_enhance_instruction/{gate}'

    def make_contracts(self, gate):
        wp = gate == 'G01'
        mode = 'WORK_PACKAGE' if wp else 'SINGLE_EXECUTION'
        six = f'{self.directory(gate)}/06_Fixture_ENH-X_{gate}_implementation_instruction.md'
        seven = f'{self.directory(gate)}/07_Fixture_ENH-X_{gate}_test_instruction.md'
        self.write(six, self.fill(GATE_TEMPLATE / SIX, dict(GATE_ID=gate, BRANCH='fixture', BASELINE_FULL_SHA=self.baseline,
            GATE_DEPENDENCIES_OR_NONE='NONE' if wp else 'G01 PASS', REQUIRED_PACKAGE_IDS_OR_NONE='P01,P02' if wp else 'NONE',
            REPO_RELATIVE_PROTECTED_PATHS_OR_NONE='upper', REPO_RELATIVE_CANDIDATE_SURFACES='src' if wp else 'other'),
            {'SINGLE_EXECUTION / WORK_PACKAGE': mode}))
        self.write(seven, self.fill(GATE_TEMPLATE / SEVEN, dict(GATE_ID=gate,
            REPO_RELATIVE_PROTECTED_PATHS_OR_NONE='oracle', REPO_RELATIVE_UPSTREAM_GUARANTEE_SURFACES='src' if wp else 'other',
            COMPLETION_REPORT_PATH_TO_BE_SPECIFIED_AT_EXECUTION=self.path('completion',gate))))
        protected = [six, seven, 'upper', 'oracle']
        if wp:
            for p, dep in [('P01','NONE'), ('P02','P01')]:
                path = f'{self.directory(gate)}/06_{gate}_{p}_fixture.md'
                self.write(path, self.fill(GATE_TEMPLATE / PXX, dict(GATE_ID=gate, PACKAGE_ID=p, PATH_06=six,
                    DEPENDENCIES_OR_NONE=dep, REPO_RELATIVE_PROTECTED_PATHS_OR_NONE='NONE',
                    REPO_RELATIVE_PACKAGE_GUARANTEE_SURFACES=f'src/{p.lower()}.py')))
                protected.append(path)
        self.contracts[gate] = protected

    def make_record(self, gate):
        record = json.loads(self.fill(GATE_TEMPLATE / '05_gate_authority.example.json', dict(GATE_ID=gate, TRIAL_NO='01')))
        def grant(role, package=None, policy='NONE', allowed=None):
            return dict(role=role, trial='01', package=package, state='ACTIVE', approval_id='D',
                        protected_sets=['S'], candidate_policy=policy, allowed_paths=allowed or [])
        record['approvals']['D'] = dict(decision='APPROVED', target_commit=self.source, decision_commit=self.decision, decision_path='owner/decision.md')
        record['protected_sets']['S'] = dict(approval_id='D', source_commit=self.source, paths=self.contracts[gate])
        record['grants'] = [grant('orchestrator'), grant('test', policy='COMPLETION_REPORT', allowed=[f'work/30_test_report/{gate}/Trial01/']),
                            grant('repair', policy='COMPLETION_REPORT', allowed=['external_harness/'])]
        if gate == 'G01':
            for p in ('P01','P02'):
                record['grants'].append(grant('package', p, allowed=[f'src/{p.lower()}.py', self.path('package',package=p), self.path('checkpoint',package=p)]))
            record['grants'].append(grant('assembly', allowed=[self.path('completion')]))
        else:
            record['grants'].append(grant('single', allowed=['other/downstream.py', self.path('completion', gate)]))
        return record

    def save(self):
        for gate, rec in self.records.items():
            self.write(f'{self.directory(gate)}/05_gate_authority.json', json.dumps(rec))
        return self.commit('fixture authority record')

    def cli(self, mode, gate='G01', trial='01', package=None, start=None, expected=0):
        argv = ['readiness', '--work-root', str(self.root), '--mode', mode, '--gate-id', gate, '--trial-no', trial]
        if package:
            argv += ['--package-id', package]
        if start:
            argv += ['--check-from', start]
        def local_transport(repo, *args):
            if args[0] == 'ls-remote':
                self.assertEqual(args[2], 'origin')
                return git(repo, args[0], args[1], str(self.remote), *args[3:])
            return git(repo, *args)
        # No fabricated ref results: ls-remote actually reads the disposable bare repository.
        with patch.object(readiness, 'git', side_effect=local_transport), patch('sys.argv', argv), contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
            code = readiness.main()
        self.assertEqual(code, expected, out.getvalue() + err.getvalue())
        if code:
            return err.getvalue()
        lines = out.getvalue().splitlines()
        self.assertEqual(lines[-1], 'OVERALL: WRITE_SCOPE_VERIFIED' if start else 'OVERALL: READY_FOR_AGENT_EXECUTION')
        return json.loads(lines[0])

    def report(self, kind, values, choices, gate='G01', trial='01', package=None):
        names = {'package': '20_implementation_reports/TEMPLATE_package_execution_status_report.md',
                 'checkpoint': '20_implementation_reports/TEMPLATE_implementation_checkpoint_report.md',
                 'completion': '20_implementation_reports/TEMPLATE_implementation_completion_report.md',
                 'decision': '30_test_report/TEMPLATE_gate_decision_report.md'}
        self.write(self.path(kind,gate,trial,package), self.fill(TEMPLATE / names[kind],
            dict(GATE_ID=gate, TRIAL_NO=trial, PACKAGE_ID=package or 'N/A', **values), choices))

    def finish_package(self, p, correct=True):
        start = self.cli('package',package=p)['current']
        implementation = 'def transform(x): return x+1\n' if p=='P01' else ('def transform(x): return 2*x\n' if correct else 'def transform(x): return x\n')
        self.write(f'src/{p.lower()}.py', implementation)
        # Ensure a semantic delta even for a deliberately faulty fixture.
        if not correct:
            self.write(f'src/{p.lower()}.py', 'def transform(x): return x-1\n')
        cp = self.commit(p)
        self.report('package', dict(CHECKPOINT_FULL_SHA_OR_NONE=cp), {'PACKAGE_COMPLETE / PACKAGE_IN_PROGRESS / PACKAGE_BLOCKED / INTERRUPTED':'PACKAGE_COMPLETE'}, package=p)
        self.report('checkpoint', dict(CHECKPOINT_FULL_SHA_OR_NONE=cp), {'PACKAGE_COMPLETE / PACKAGE_BLOCKED':'PACKAGE_COMPLETE'}, package=p)
        self.commit('actual package report templates')
        self.cli('package',package=p,start=start)
        self.sync()
        return cp

    def finish_candidate(self, correct=True):
        self.finish_package('P01')
        self.finish_package('P02', correct)
        candidate = self.cli('assembly')['current']
        self.report('completion', dict(FIXED_TRIAL_CANDIDATE_FULL_SHA_OR_NONE=candidate, FIXED_TRIAL_CANDIDATE_FULL_SHA=candidate),
                    {'READY_FOR_TEST / BLOCKED':'READY_FOR_TEST'})
        self.commit('actual completion template')
        self.cli('assembly',start=candidate)
        self.sync()
        return candidate

    def verdict(self, candidate, result, *, authorize=True, trial='01', tested=None):
        start = self.cli('test',trial=trial)['current'] if authorize else self.head()
        self.report('decision', dict(FIXED_TRIAL_CANDIDATE_FULL_SHA=candidate, TESTED_REPOSITORY_FULL_SHA=tested or candidate,
                    APPROVED_07_SOURCE_FULL_SHA=self.source, TEST_PREFLIGHT_START_FULL_SHA=start,
                    CLASSIFICATION_OR_NA='TEST_ENVIRONMENT_DEFECT' if result=='BLOCKED' else 'N/A'),
                    {'Gate decision: PASS / FAIL / BLOCKED':f'Gate decision: {result}',
                     'SAME_TRIAL / NEW_TRIAL_BY_EXPLICIT_DECISION / N/A':'SAME_TRIAL' if result=='BLOCKED' else 'N/A'}, trial=trial)
        self.commit('actual 999 template')
        if authorize:
            self.cli('test',trial=trial,start=start)
        self.sync()

    def oracle(self, candidate):
        wt = self.base / 'candidate'
        self.git('worktree','add','--detach',str(wt),candidate)
        try:
            self.assertEqual(subprocess.check_output(['git','-C',str(wt),'rev-parse','HEAD'], text=True).strip(),candidate)
            result = subprocess.run([sys.executable,'-B','-m','oracle.check'],cwd=wt,capture_output=True)
            return result.returncode
        finally:
            self.git('worktree','remove',str(wt))

    def test_real_prompt_materialization(self):
        for name in TOOLS:
            self.assertEqual((self.root / '40_operator_workflows/tools' / name).read_bytes(), (TEMPLATE / '40_operator_workflows/tools' / name).read_bytes())
        for name in set(readiness.PROMPTS.values()):
            self.assertEqual(readiness.assignments((self.prompts / name).read_text()), self.values)
        default = self.repo / 'default'
        default.mkdir()
        d = materialize(TEMPLATE, default, dict(self.values, WORK_ROOT='default', WORK_DIR_NAME='default', RUN_ID='FIXTURE-DEFAULT'))
        self.assertFalse((d / readiness.PROMPTS['repair']).exists())
        self.assertTrue((self.prompts / readiness.PROMPTS['repair']).exists())
        with self.assertRaises(ValueError):
            materialize(TEMPLATE, self.root, dict(self.values,RUN_ID='OTHER'),True)

    def test_normal_route_actual_templates(self):
        self.cli('orchestrator')
        self.cli('single',gate='G02',expected=2)
        self.cli('package',package='P02',expected=2)
        self.cli('assembly',expected=2)
        candidate = self.finish_candidate()
        self.assertEqual(self.oracle(candidate),0)
        self.verdict(candidate,'PASS')
        self.cli('single',gate='G02')
        self.cli('test',expected=2)

    def test_remote_ref_and_write_scope(self):
        start = self.cli('package',package='P01')['current']
        self.write('src/p02.py','out of package scope')
        self.commit('unpublished change')
        self.assertIn('remote HEAD mismatch', self.cli('package',package='P01',expected=2))
        self.assertIn('outside permitted scope', self.cli('package',package='P01',start=start,expected=2))

    def test_formal_fail_actual_templates(self):
        candidate = self.finish_candidate(False)
        self.assertNotEqual(self.oracle(candidate),0)
        self.verdict(candidate,'FAIL')
        self.cli('single',gate='G02',expected=2)
        self.make_remediation(candidate)
        start = self.cli('remediation',trial='02')['current']
        self.write('src/p02.py', 'def transform(x): return 2*x\n')
        repaired = self.commit('actual fixture remediation')
        self.report('completion', dict(FIXED_TRIAL_CANDIDATE_FULL_SHA_OR_NONE=repaired, FIXED_TRIAL_CANDIDATE_FULL_SHA=repaired,
                    PREVIOUS_FAILED_CANDIDATE_SHA_OR_NA=candidate), {'READY_FOR_TEST / BLOCKED':'READY_FOR_TEST'}, trial='02')
        self.commit('new Trial completion'); self.cli('remediation',trial='02',start=start); self.sync()
        self.assertNotEqual(candidate,repaired)
        self.assertEqual(self.oracle(repaired),0)
        self.verdict(repaired,'PASS',trial='02')
        self.cli('single',gate='G02')

    def make_remediation(self, candidate):
        rem = f'{self.directory("G01")}/08_ENH-X_G01_02_Remediation_Instruction.md'
        self.write(rem,self.fill(GATE_TEMPLATE / EIGHT, dict(GATE_ID='G01',TRIAL_NO='02',FAILED_TRIAL_ID='01',PREVIOUS_FAILED_CANDIDATE_SHA=candidate,
            FAILED_GATE_DECISION_PATH=self.path('decision')),
            {'- Remediation Mode: DELTA / CONSOLIDATED':'- Remediation Mode: CONSOLIDATED',
             '- Execution Mode: SINGLE_EXECUTION / WORK_PACKAGE':'- Execution Mode: SINGLE_EXECUTION',
             '- Original Gate semantic claim remains valid: YES / NO':'- Original Gate semantic claim remains valid: YES',
             '- Original Acceptance Criteria remain valid: YES / NO':'- Original Acceptance Criteria remain valid: YES'}))
        target=self.commit('actual 08 template')
        self.write('owner/decision2.md','SYNTHETIC FIXTURE ONLY')
        d=self.commit('fixture remediation decision')
        r=self.records['G01']; r['active_trial']='02'
        r['approvals']['D2']=dict(decision='APPROVED',target_commit=target,decision_commit=d,decision_path='owner/decision2.md')
        r['protected_sets']['S2']=dict(approval_id='D2',source_commit=target,paths=[rem])
        r['grants'].append(dict(role='remediation',trial='02',package=None,state='ACTIVE',approval_id='D2',protected_sets=['S','S2'],candidate_policy='NONE',allowed_paths=['src/p02.py',self.path('completion',trial='02')]))
        r['grants'].append(dict(role='test',trial='02',package=None,state='ACTIVE',approval_id='D2',protected_sets=['S','S2'],candidate_policy='COMPLETION_REPORT',allowed_paths=['work/30_test_report/G01/Trial02/']))
        self.save(); self.sync()

    def test_blocked_repair_actual_templates(self):
        candidate=self.finish_candidate()
        self.verdict(candidate,'BLOCKED',tested='NONE')
        start=self.cli('repair')['current']
        self.write('external_harness/fixture.txt','repair outside candidate')
        self.commit('repair fixture')
        self.cli('repair',start=start)
        self.sync()
        self.assertEqual(self.cli('test')['candidate'],candidate)

    def test_remediation_requires_historical_test_grant(self):
        candidate = self.finish_candidate(False)
        test_grant = next(g for g in self.records['G01']['grants'] if g['role'] == 'test')
        test_grant['state'] = 'REVOKED'
        self.save(); self.sync()
        self.verdict(candidate, 'FAIL', authorize=False)
        self.make_remediation(candidate)
        self.cli('remediation', trial='02', expected=2)

    def test_blocked_resume_requires_historical_test_grant(self):
        candidate = self.finish_candidate()
        test_grant = next(g for g in self.records['G01']['grants'] if g['role'] == 'test')
        test_grant['state'] = 'REVOKED'
        self.save(); self.sync()
        self.verdict(candidate, 'BLOCKED', authorize=False)
        test_grant['state'] = 'ACTIVE'
        self.save(); self.sync()
        self.cli('repair', expected=2)
        self.cli('test', expected=2)

    def test_remediation_requires_exact_tested_candidate(self):
        candidate = self.finish_candidate(False)
        self.verdict(candidate, 'FAIL')
        path = self.path('decision')
        self.write(path, (self.repo / path).read_text().replace(f'- Tested Repository State: {candidate}', f'- Tested Repository State: {self.baseline}'))
        self.commit('invalid tested identity'); self.sync()
        self.make_remediation(candidate)
        self.cli('remediation', trial='02', expected=2)

    def test_test_grant_needs_decision_scope(self):
        self.finish_candidate()
        next(g for g in self.records['G01']['grants'] if g['role']=='test')['allowed_paths'] = []
        self.save(); self.sync()
        self.assertIn('test grant cannot publish 999', self.cli('test',expected=2))


if __name__ == '__main__':
    unittest.main()
