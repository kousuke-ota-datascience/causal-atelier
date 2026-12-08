"""Additional adversarial/behavioral review of issue26-v1 (synthetic Git fixtures)."""
import subprocess
import sys
import unittest

from gate_authority import AuthorityError
import test_readiness_integration
from validate_agent_execution_readiness import checkout
from workflow_evidence import check_write_scope

class AdversarialTests(unittest.TestCase):
    def setUp(self):
        self.f = test_readiness_integration.IntegrationTests()
        self.addCleanup(self.f.doCleanups)
        self.f.setUp()

    def test_checkpoint_report_missing(self):
        f = self.f
        f.finish_package('P01')
        (f.repo / f.path('checkpoint', package='P01')).unlink()
        f.commit('removed checkpoint report')
        with self.assertRaisesRegex(AuthorityError, 'missing or ambiguous path'):
            f.check('package', package='P02')

    def test_checkpoint_report_mismatch(self):
        f = self.f
        cp = f.finish_package('P01')
        path = f.path('checkpoint', package='P01')
        f.write(path, (f.repo / path).read_text().replace(cp, f.source))
        f.commit('different checkpoint identity')
        with self.assertRaisesRegex(AuthorityError, 'checkpoint report identity mismatch'):
            f.check('package', package='P02')

    def test_blank_conflicting_header(self):
        f = self.f
        f.finish_package('P01')
        path = f.path('package', package='P01')
        f.write(path, '- State:\n' + (f.repo / path).read_text())
        f.commit('blank duplicate header')
        with self.assertRaisesRegex(AuthorityError, 'empty or unresolved report header'):
            f.check('package', package='P02')

    def test_case_duplicate_header(self):
        f = self.f
        f.finish_package('P01')
        path = f.path('package', package='P01')
        f.write(path, (f.repo / path).read_text() + '- state: PACKAGE_BLOCKED\n')
        f.commit('case duplicate header')
        with self.assertRaisesRegex(AuthorityError, 'duplicate report header'):
            f.check('package', package='P02')

    def test_protected_mode_change(self):
        f = self.f
        f.git('update-index', '--chmod=+x', 'upper/req.md')
        f.git('commit', '-qm', 'mode change')
        with self.assertRaisesRegex(AuthorityError, 'protected content changed'):
            f.check('package', package='P01')

    def test_protected_deletion_and_symlink(self):
        f = self.f
        path = f.repo / 'upper/req.md'
        path.unlink()
        f.commit('removed protected file')
        with self.assertRaises(AuthorityError):
            f.check('package', package='P01')
        path.symlink_to('../src/p01.py')
        f.commit('symlink protected file')
        with self.assertRaises(AuthorityError):
            f.check('package', package='P01')

    def test_decision_source_is_not_writable(self):
        f = self.f
        g = next(g for g in f.records['G01']['grants'] if g['role'] == 'package')
        g['allowed_paths'].append('owner/')
        f.save()
        with self.assertRaisesRegex(AuthorityError, 'write scope overlaps'):
            f.check('package', package='P01')

    def test_science_registration_is_not_output(self):
        f = self.f
        candidate = f.finish_candidate()
        prefix = 'work/30_test_report/G01/Trial01/science/'
        reg = prefix + 'registration.json'
        f.write(reg, '{"fixed": true}')
        target = f.commit('registration')
        f.write('owner/science.md', 'synthetic')
        decision = f.commit('science permission')
        r = f.records['G01']
        r['approvals']['D2'] = dict(decision='APPROVED', target_commit=target, decision_commit=decision, decision_path='owner/science.md')
        r['grants'].append(dict(role='science', trial='01', package=None, state='ACTIVE', approval_id='D2', protected_sets=['S'], candidate_policy=candidate, allowed_paths=[prefix], registration_path=reg, registration_commit=target))
        f.save()
        with self.assertRaisesRegex(AuthorityError, 'write scope overlaps'):
            f.check('science')
        with self.assertRaisesRegex(AuthorityError, 'write scope overlaps'):
            f.check('test')
        r['grants'][-1]['allowed_paths'] = [prefix + 'result.json']
        next(g for g in r['grants'] if g['role'] == 'test')['allowed_paths'] = [f.path('decision')]
        f.save()
        f.check('science')
        f.check('test')

    def test_actual_git_fetch_push_url_mismatch(self):
        f = self.f
        f.git('remote', 'add', 'origin', 'https://github.com/fixture/repo.git')
        f.git('remote', 'set-url', '--push', 'origin', 'https://github.com/other/repo.git')
        with self.assertRaisesRegex(AuthorityError, 'fetch/push remote mismatch'):
            checkout(f.repo, 'fixture', 'origin', 'fixture/repo')
        f.git('remote', 'set-url', '--push', 'origin', 'git@github.com:fixture/repo.git')
        f.git('remote', 'set-url', '--add', '--push', 'origin', 'https://github.com/fixture/repo.git')
        with self.assertRaisesRegex(AuthorityError, 'ambiguous fetch/push remote'):
            checkout(f.repo, 'fixture', 'origin', 'fixture/repo')

    def test_a_b_design_and_upper_boundary(self):
        f = self.f
        dd = 'work/00_enhance_background/Revised_requirements_definition_documents/30_detailed_design.md'
        g = next(g for g in f.records['G01']['grants'] if g['role'] == 'package' and g['package'] == 'P01')
        g['allowed_paths'].append(dd)
        start = f.save()
        grant = f.check('package', package='P01')
        self.assertFalse((f.repo / dd).exists())
        f.write(dd, 'A: internal function returns x + 1\n')
        f.write('src/p01.py', 'def transform(x): return x + 1\n')
        a = f.commit('A new internal design')
        check_write_scope(f.repo, start, a, grant['allowed_paths'])
        # B reuses the same DD asset while preserving the external behavior.
        f.write(dd, 'B: internal helper implements x + 1\n')
        f.write('src/p01.py', 'def _helper(x): return x + 1\ndef transform(x): return _helper(x)\n')
        b = f.commit('B refine design')
        check_write_scope(f.repo, a, b, grant['allowed_paths'])
        namespace = {}
        exec((f.repo / 'src/p01.py').read_text(), namespace)
        self.assertEqual([namespace['transform'](x) for x in (-1, 0, 2)], [0, 1, 3])
        f.write('upper/req.md', 'changed upper contract')
        changed = f.commit('upper change')
        with self.assertRaisesRegex(AuthorityError, 'outside permitted scope'):
            check_write_scope(f.repo, b, changed, grant['allowed_paths'])
        with self.assertRaisesRegex(AuthorityError, 'protected content changed'):
            f.check('package', package='P01')


    def test_local_reopen_before_candidate(self):
        f = self.f
        first = f.finish_package('P01')
        f.finish_package('P02')
        f.check('assembly')
        f.write('src/p01.py', 'changed shared implementation surface')
        f.commit('checkpoint surface changed')
        with self.assertRaises(AuthorityError):
            f.check('assembly')
        # Operator records the observed invalidation, not a new grant.
        for p in ('P01', 'P02'):
            path = f.path('package', package=p)
            text = (f.repo / path).read_text().replace('State: PACKAGE_COMPLETE', 'State: PACKAGE_BLOCKED')
            f.write(path, text + '\n## Invalidation\nCheckpoint closure needs scoped re-verification.\n')
        f.commit('operator records stale checkpoints')
        f.check('package', package='P01')
        with self.assertRaises(AuthorityError):
            f.check('package', package='P02')
        fresh = f.finish_package('P01')
        self.assertNotEqual(first, fresh)
        f.check('package', package='P02')
        # P02 has no source delta; a new checkpoint records re-verification
        # against the changed dependency, without inventing a code commit.
        checkpoint = f.head()
        p = 'P02'
        f.write(f.path('package', package=p), f.common() + f'- Package: {p}\n- State: PACKAGE_COMPLETE\n- Implementation checkpoint SHA: {checkpoint}\n')
        f.write(f.path('checkpoint', package=p), f.common() + f'- Package: {p}\n- Package status: PACKAGE_COMPLETE\n- Implementation checkpoint SHA: {checkpoint}\n')
        f.commit('P02 re-verification evidence')
        f.check('assembly')
        self.assertEqual(f.check('assembly')['approval_id'], 'D')

    def test_regression_contrast_raw_evidence(self):
        # Independent fixed expectations for a toy baseline/candidate pair.
        # Execute assertions separately so a shared first failure cannot mask
        # a second, new regression. This is not a production classifier.
        baseline, candidate = (-1, 1), (-1, 2)
        def results(values):
            return [subprocess.run([sys.executable, '-c', f'assert {actual} == {expected}'], capture_output=True).returncode
                    for actual, expected in zip(values, (0, 1))]
        self.assertEqual(results(baseline), [1, 0])
        self.assertEqual(results(candidate), [1, 1])
        missing = subprocess.run([sys.executable, '-c', 'import issue26_fixture_nonexistent_dependency'], capture_output=True)
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn(b'ModuleNotFoundError', missing.stderr)
        # Observations: existing assertion failure, new regression, and missing
        # prerequisite. Not-run and out-of-scope checks have no exit status.

    def test_nonselected_owner_decision_source_is_not_writable(self):
        f = self.f
        f.write('other_owner/decision.md', 'other synthetic decision')
        decision = f.commit('other decision')
        r = f.records['G01']
        r['approvals']['D2'] = dict(decision='APPROVED', target_commit=f.source, decision_commit=decision, decision_path='other_owner/decision.md')
        next(g for g in r['grants'] if g['role'] == 'package')['allowed_paths'].append('other_owner/')
        f.save()
        with self.assertRaisesRegex(AuthorityError, 'write scope overlaps'):
            f.check('package', package='P01')


if __name__ == '__main__':
    unittest.main()
