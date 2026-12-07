#!/usr/bin/env python3
"""Authority-aware readiness. Mechanical eligibility, not Owner authentication or acceptance."""
from __future__ import annotations

import argparse
import json
import re
import sys
import subprocess
from pathlib import Path

from gate_authority import (AuthorityError, ancestor, entry, full_commit, git,
                            load_record, require, safe_path, validate_authority)
from workflow_evidence import (check_guarantee_identity, check_write_scope,
                               completion_candidate, decision_candidate, header,
                               package_checkpoint, report_path, scope_identity)
from workflow_metadata import (metadata_field, normalize_token, parse_dependencies,
                               parse_execution_mode, parse_gate_dependencies,
                               parse_required_packages)

VERSION = 'issue26-v1'
PROMPTS = {
    'single': '10_normal_execution_01_single_execution_coding_agent_prompt.md',
    'package': '10_normal_execution_02_work_package_coding_agent_prompt.md',
    'assembly': '20_candidate_assembly_01_work_package_candidate_assembly_agent_prompt.md',
    'test': '30_independent_verification_01_test_agent_prompt.md',
    'repair': '31_blocked_test_repair_01_test_infrastructure_agent_prompt.md',
    'remediation': '40_fail_remediation_01_fail_rework_coding_agent_prompt.md',
    'orchestrator': '50_orchestration_01_gate_orchestrator_prompt.md',
    'science': '30_independent_verification_01_test_agent_prompt.md',
}
FIXED = ('PROJECT_NAME', 'ENHANCE_ID', 'ENHANCE_SHORT_ID', 'BRANCH_NAME', 'REMOTE_NAME',
         'WORK_ROOT', 'WORK_DIR_NAME', 'REPOSITORY', 'RUN_ID', 'WORKFLOW_VERSION')


def read_text(repo, commit, path):
    require(entry(repo, commit, path)[1] == 'blob', f'not regular file: {path}')
    text = git(repo, 'show', f'{commit}:{path}').decode('utf-8')
    require('{{' not in text and 'KEEP_THIS_SEMANTIC_SENTENCE' not in text, f'unmaterialized contract: {path}')
    return text


def paths(text, label, allow_none=False):
    value = metadata_field(text, label)
    if allow_none and value == 'NONE':
        return []
    require(bool(value), f'missing {label}')
    result = [safe_path(p.strip()) for p in value.split(',')]
    require(len(result) == len(set(result)), f'duplicate {label}')
    return result


def exact_path(repo, current, path):
    # ls-tree with literal path distinguishes absence from a malformed existing entry.
    return bool(git(repo, 'ls-tree', '-z', current, '--', ':(literal)' + safe_path(path)))


def unique_file(repo, current, directory, pattern):
    raw = git(repo, 'ls-tree', '-z', current, '--', ':(literal)' + directory)
    require(bool(raw), f'missing directory: {directory}')
    names = git(repo, 'ls-tree', '-z', f'{current}:{directory}')
    matches = [row.split(b'\t', 1)[1].decode('utf-8') for row in names.split(b'\0') if row and re.fullmatch(pattern, row.split(b'\t', 1)[1].decode('utf-8'))]
    require(len(matches) == 1, f'contract resolver count={len(matches)}: {directory}/{pattern}')
    return directory + '/' + matches[0]


def overlaps(a, b):
    a, b = a.rstrip('/'), b.rstrip('/')
    return a == b or a.startswith(b + '/') or b.startswith(a + '/')


class Readiness:
    def __init__(self, repo, current, identity, enhance_id, short_id):
        self.repo, self.current, self.identity = repo, full_commit(repo, current), identity
        self.enhance_id, self.short_id = enhance_id, short_id
        self.evidence_identity = dict(identity, enhance_id=enhance_id)
        self.root = identity['work_root']
        self.gate = identity['gate_id']
        self.directory = self.root + '/10_enhance_instruction/' + self.gate
        self.authority = self.directory + '/05_gate_authority.json'
        self.record = load_record(repo, current, self.authority)
        require(self.record.get('schema_version') == 1 and all(self.record.get(k) == v for k, v in identity.items()), 'current authority identity mismatch')
        require(type(self.record.get('acceptance_revoked')) is bool, 'invalid acceptance revocation field')
        self.trial = self.record.get('active_trial')
        require(isinstance(self.trial, str) and re.fullmatch(r'0[1-9]|[1-9][0-9]', self.trial), 'invalid active Trial')
        self.six = unique_file(repo, current, self.directory, r'06_(?!.*_P[0-9]{2}_).*\.md')
        self.seven = unique_file(repo, current, self.directory, r'07_.*\.md')
        self.six_text, self.seven_text = self.text(self.six), self.text(self.seven)
        for text in (self.six_text, self.seven_text):
            require(metadata_field(text, 'Gate') == self.gate, 'contract Gate mismatch')
        self.mode = parse_execution_mode(metadata_field(self.six_text, 'Execution mode'))
        self.packages = parse_required_packages(metadata_field(self.six_text, 'Required packages'))
        require((self.mode == 'WORK_PACKAGE') == bool(self.packages), 'mode/package mismatch')
        require('P00' not in self.packages, 'P00 is not an execution package')
        self.pxx = {p: unique_file(repo, current, self.directory, rf'06_{self.gate}_{p}_.*\.md') for p in self.packages}
        self.required = [self.six, self.seven]
        self.package_required = {}
        self.package_gate_deps = {}
        self.deps = {}
        self.gate_deps = {x.identifier for x in parse_gate_dependencies(metadata_field(self.six_text, 'Depends on'))}
        self.candidate_paths = paths(self.six_text, 'Candidate paths')
        self.guarantee_paths = paths(self.seven_text, 'Guarantee paths')
        self.checkpoint_paths = {}
        for text in (self.six_text, self.seven_text):
            self.required.extend(paths(text, 'Protected inputs', allow_none=True))
        for p, path in self.pxx.items():
            text = self.text(path)
            require(metadata_field(text, 'Gate') == self.gate and metadata_field(text, 'Package') == p, 'Pxx identity mismatch')
            require(normalize_token(metadata_field(text, 'Self-containment')) == 'MUST' and normalize_token(metadata_field(text, 'Information isolation')) == 'MUST', 'Pxx isolation metadata missing')
            self.package_required[p] = [path, *paths(text, 'Protected inputs', allow_none=True)]
            self.checkpoint_paths[p] = paths(text, 'Checkpoint paths')
            refs = parse_dependencies(metadata_field(text, 'Depends on'))
            self.deps[p] = {r.identifier for r in refs if r.kind == 'package'}
            require(self.deps[p] <= set(self.packages) - {p}, 'unknown or self package dependency')
            self.package_gate_deps[p] = {r.identifier for r in refs if r.kind == 'gate'}
            require(self.gate not in self.package_gate_deps[p], 'self Gate dependency')
        for p in self.packages:
            self.package_closure(p, set())
        require(self.gate not in self.gate_deps, 'self Gate dependency')

    def text(self, path):
        return read_text(self.repo, self.current, path)

    def package_closure(self, p, stack):
        require(p not in stack, 'cyclic package dependency')
        return self.deps[p] | set().union(*(self.package_closure(q, stack | {p}) for q in self.deps[p]))

    def evidence(self, kind, trial=None, package=None):
        return report_path(self.evidence_identity, trial or self.trial, self.short_id, kind, package)

    def exists(self, path):
        return exact_path(self.repo, self.current, path)

    def decision(self, trial=None):
        trial = trial or self.trial
        fields = header(self.repo, self.current, self.evidence('decision', trial))
        scope_identity(fields, self.evidence_identity, trial)
        require(fields.get('Gate decision') in {'PASS', 'FAIL', 'BLOCKED'}, 'invalid Gate decision')
        return fields

    def candidate(self, trial=None):
        return completion_candidate(self.repo, self.current, self.evidence_identity, trial or self.trial, self.short_id)

    def no_fixed_candidate(self):
        path = self.evidence('completion')
        if not self.exists(path):
            return True
        fields = header(self.repo, self.current, path)
        scope_identity(fields, self.evidence_identity, self.trial)
        return fields.get('Status') == 'BLOCKED' and fields.get('Fixed Trial Candidate SHA') == 'NONE'

    def checkpoint(self, p):
        sha = package_checkpoint(self.repo, self.current, self.evidence_identity, self.trial, self.short_id, p)
        check_guarantee_identity(self.repo, sha, self.current, [self.pxx[p], *self.checkpoint_paths[p]])
        return sha

    def assembly_chain(self, candidate=None):
        checkpoints = {p: self.checkpoint(p) for p in self.packages}
        for p in self.packages:
            for dep in self.deps[p]:
                ancestor(self.repo, checkpoints[dep], checkpoints[p])
            if candidate is not None:
                ancestor(self.repo, checkpoints[p], candidate)
        return checkpoints

    def required_for(self, packages):
        return [*self.required, *(path for p in packages for path in self.package_required[p])]

    def verify_gate_deps(self, stack, packages):
        require(self.gate not in stack, 'cyclic Gate dependency')
        gates = self.gate_deps | set().union(*(self.package_gate_deps[p] for p in packages))
        for gate in sorted(gates):
            upstream = Readiness(self.repo, self.current, dict(self.identity, gate_id=gate), self.enhance_id, self.short_id)
            require(gate not in stack | {self.gate}, 'cyclic Gate dependency')
            upstream.accepted(stack | {self.gate})

    def historical_decision(self, trial, expected):
        """Check prior independent authority, including non-PASS routing evidence."""
        fields = self.decision(trial)
        require(fields['Gate decision'] == expected, 'unexpected historical Gate decision')
        candidate = self.candidate(trial)
        require(fields.get('Fixed Trial Candidate SHA') == candidate, 'decision candidate mismatch')
        tested = fields.get('Tested Repository State')
        if expected in {'PASS', 'FAIL'}:
            require(tested == candidate, 'terminal decision tested candidate mismatch')
        elif tested != 'NONE':
            full_commit(self.repo, tested)  # BLOCKED may record a failed identity audit.
        prior = full_commit(self.repo, fields.get('Authority record SHA'))
        ancestor(self.repo, prior, self.current)
        require(prior != self.current, 'decision authority must precede publication')
        past = Readiness(self.repo, prior, self.identity, self.enhance_id, self.short_id)
        require(past.trial == trial and past.candidate() == candidate, 'historical decision authority mismatch')
        frozen = full_commit(self.repo, fields.get('Verification contract SHA'))
        ancestor(self.repo, frozen, prior)
        require(entry(self.repo, frozen, past.seven) == entry(self.repo, prior, past.seven)
                == entry(self.repo, candidate, past.seven), 'historical verification contract mismatch')
        if past.exists(past.evidence('decision')):
            require(past.decision()['Gate decision'] == 'BLOCKED', 'test start already had terminal decision')
        check_guarantee_identity(self.repo, candidate, prior, past.candidate_paths)
        past_required = past.required_for(past.packages)
        rem = f'{past.directory}/08_{past.enhance_id}_{past.gate}_{past.trial}_Remediation_Instruction.md'
        if past.exists(rem):
            past_required.append(rem)
        else:
            past.assembly_chain(candidate)
        approved = past.authorize('test', None, candidate, past_required)
        protected = [path for key in approved['protected_sets'] for path in past.record['protected_sets'][key]['paths']]
        return candidate, prior, protected

    def accepted(self, stack):
        candidate = decision_candidate(self.repo, self.current, self.evidence_identity, self.trial, self.short_id, self.seven)
        require(self.record.get('acceptance_revoked') is not True, 'upstream acceptance revoked')
        _, prior, protected = self.historical_decision(self.trial, 'PASS')
        check_guarantee_identity(self.repo, prior, self.current, protected)
        check_guarantee_identity(self.repo, candidate, self.current, self.guarantee_paths)
        self.verify_gate_deps(stack, self.packages)

    def authorize(self, role, package, candidate, required):
        result = validate_authority(self.repo, current=self.current, record_path=self.authority,
                                    identity=self.identity, role=role, trial=self.trial, package=package,
                                    required_paths=list(dict.fromkeys(required)), candidate=candidate)
        allowed = result['allowed_paths']
        if role == 'science':
            grant = next(g for g in self.record['grants'] if (g.get('role'), g.get('trial'), g.get('package')) == (role, self.trial, package))
            require(self.record['approvals'][grant['approval_id']]['target_commit'] == grant.get('registration_commit'), 'science approval must bind registration commit')
            ancestor(self.repo, candidate, grant['registration_commit'])
        roots = [self.root + '/10_enhance_instruction', self.root + '/40_operator_workflows']
        sets = self.record['protected_sets']
        for key in result['protected_sets']:
            roots.extend(sets[key]['paths'])
        # Preserve every Owner decision locator in the current Gate record, not
        # only those selected by this execution grant.
        for approval in self.record['approvals'].values():
            require(isinstance(approval, dict), 'invalid approval record')
            roots.append(safe_path(approval.get('decision_path')))
        # Registration is frozen management evidence, not writable raw output.
        for grant in self.record['grants']:
            if grant.get('role') == 'science' and grant.get('trial') == self.trial:
                roots.append(safe_path(grant.get('registration_path')))
        for path in allowed:
            require(not any(overlaps(path, root) for root in roots), 'write scope overlaps protected authority/contract')
        report20 = f'{self.root}/20_implementation_reports/{self.gate}/Trial{self.trial}/'
        report30 = f'{self.root}/30_test_report/{self.gate}/Trial{self.trial}/'
        if role in {'assembly', 'test', 'science', 'orchestrator'}:
            prefix = report20 if role == 'assembly' else report30
            require(not allowed if role == 'orchestrator' else all(p.startswith(prefix) for p in allowed), 'role write scope invalid')
            if role == 'assembly':
                require(not any(overlaps(p, report20 + 'packages') for p in allowed), 'assembly cannot rewrite package evidence')
            if role == 'test':
                decision_path = self.evidence('decision')
                require(any(decision_path == p or (p.endswith('/') and decision_path.startswith(p))
                            for p in allowed), 'test grant cannot publish 999')
            if role == 'science':
                require(not any(overlaps(p, self.evidence('decision')) for p in allowed), 'science runner cannot write Gate decision')
        elif role == 'repair':
            roots = self.candidate_paths + [self.root + '/20_implementation_reports', self.root + '/30_test_report']
            require(not any(overlaps(p, root) for p in allowed for root in roots), 'repair may not alter candidate or canonical reports')
        else:
            require(not any(overlaps(p, self.root + '/30_test_report') for p in allowed), 'coding cannot write independent evidence')
            implementation = self.root + '/20_implementation_reports/'
            detail = f'{implementation}{self.gate}/{self.enhance_id}_{self.gate}_implementation_report_detail.md'
            require(all(not overlaps(p, implementation) or p.startswith(report20) or p == detail for p in allowed), 'coding cannot rewrite other Gate/Trial evidence')
            if role == 'package':
                package_prefix = self.evidence('package', package=package).removesuffix('__status.md')
                require(all(not overlaps(p, report20) or p.startswith(package_prefix + '_') for p in allowed), 'package cannot rewrite other package/candidate evidence')
            background = self.root + '/00_enhance_background/'
            dd = background + 'Revised_requirements_definition_documents/30_detailed_design'
            require(all(not overlaps(p, background) or p.rstrip('/') == dd + '.md' or p.rstrip('/') == dd or p.startswith(dd + '/') for p in allowed), 'coding cannot change upper planning documents')
        return result

    def failed_candidate_for_remediation(self, remediation, trial):
        text = self.text(remediation)
        require(metadata_field(text, 'Gate') == self.gate and metadata_field(text, 'New Trial') == trial, '08 identity mismatch')
        require(metadata_field(text, 'Remediation Mode') == 'CONSOLIDATED' and metadata_field(text, 'Execution Mode') == 'SINGLE_EXECUTION', 'unsupported direct remediation mode')
        require(metadata_field(text, 'Original Gate semantic claim remains valid') == 'YES' and metadata_field(text, 'Original Acceptance Criteria remain valid') == 'YES', 'contract defect requires amendment')
        old = metadata_field(text, 'Failed Trial')
        require(re.fullmatch(r'0[1-9]|[1-9][0-9]', old) and int(old) < int(trial), 'invalid failed Trial')
        failed, _, _ = self.historical_decision(old, 'FAIL')
        require(failed == metadata_field(text, 'Previous Failed Candidate SHA'), 'missing exact formal FAIL')
        require(entry(self.repo, failed, self.seven) == entry(self.repo, self.current, self.seven), 'formal FAIL remediation cannot change 07')
        return failed

    def evaluate(self, role, trial, package=None):
        require(trial == self.trial, 'requested Trial is not active')
        if role == 'single':
            require(self.mode == 'SINGLE_EXECUTION', 'single mode mismatch')
        if role in {'package', 'assembly'}:
            require(self.mode == 'WORK_PACKAGE', 'package mode mismatch')
        candidate = None
        active_packages = self.packages
        if role == 'package':
            require(package in self.packages, 'unassigned package')
            active_packages = sorted({package} | self.package_closure(package, set()))
        elif role == 'orchestrator':
            active_packages = ()
        required = self.required_for(active_packages)
        completion = self.evidence('completion')
        decision = self.evidence('decision')
        remediation = f'{self.directory}/08_{self.enhance_id}_{self.gate}_{trial}_Remediation_Instruction.md'
        has_remediation = self.exists(remediation)
        if has_remediation:
            required.append(remediation)
        if role in {'single', 'package', 'assembly'}:
            require(not has_remediation and self.no_fixed_candidate() and not self.exists(decision), 'normal execution after candidate/decision or formal remediation')
        if role == 'package':
            require(package in self.packages, 'unassigned package')
            status = self.evidence('package', package=package)
            if self.exists(status):
                fields = header(self.repo, self.current, status)
                scope_identity(fields, self.evidence_identity, self.trial)
                require(fields.get('Package') == package and fields.get('State') in {'PACKAGE_IN_PROGRESS', 'PACKAGE_BLOCKED', 'INTERRUPTED'}, 'completed or invalid package status')
            for dep in sorted(self.package_closure(package, set())):
                self.checkpoint(dep)
        if role == 'assembly':
            self.assembly_chain()
        if role in {'test', 'science', 'repair'}:
            candidate = self.candidate()
            if not has_remediation:
                self.assembly_chain(candidate)
            check_guarantee_identity(self.repo, candidate, self.current, self.candidate_paths)
            if self.exists(decision):
                d = self.decision()
                require(d.get('Gate decision') == 'BLOCKED' and d.get('Fixed Trial Candidate SHA') == candidate, 'terminal decision or mismatched prior candidate')
                self.historical_decision(trial, 'BLOCKED')
            if role == 'repair':
                require(self.exists(decision), 'repair needs prior BLOCKED evidence')
                require(d.get('Blocker classification') in {'TEST_IMPLEMENTATION_DEFECT', 'TEST_ORCHESTRATION_DEFECT', 'TEST_ENVIRONMENT_DEFECT'} and d.get('Trial identity handling') == 'SAME_TRIAL', 'not authorized same-Trial test-side repair')
            if has_remediation:
                previous = self.failed_candidate_for_remediation(remediation, trial)
                require(previous != candidate, 'unchanged failed candidate')
                require(any(entry(self.repo, previous, p) != entry(self.repo, candidate, p) for p in self.candidate_paths), 'no candidate-surface remediation')
        if role == 'remediation':
            require(has_remediation and self.no_fixed_candidate() and not self.exists(decision) and package is None, 'only consolidated single remediation supported before candidate')
            self.failed_candidate_for_remediation(remediation, trial)
        result = self.authorize(role, package, candidate, required)
        self.verify_gate_deps(set(), active_packages)
        return result


def assignments(text):
    out = {}
    for key in FIXED:
        matches = re.findall(rf'(?m)^{key}=([^\r\n]+)$', text)
        require(len(matches) == 1 and '{{' not in matches[0], f'unresolved or duplicate {key}')
        out[key] = matches[0]
    return out


def checkout(repo, branch, remote, repository, expected_remote=None):
    require(git(repo, 'branch', '--show-current').decode().strip() == branch, 'wrong branch')
    require(not git(repo, 'status', '--porcelain', '--untracked-files=all').strip(), 'dirty worktree')
    for options in (('--all',), ('--push', '--all')):
        urls = git(repo, 'remote', 'get-url', *options, remote).decode().splitlines()
        require(len(urls) == 1, 'ambiguous fetch/push remote')
        match = re.fullmatch(r'(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)([^/]+/[^/]+?)(?:\.git)?', urls[0])
        require(match and match.group(1).lower() == repository.lower(), 'repository fetch/push remote mismatch')
    head = git(repo, 'rev-parse', 'HEAD').decode().strip()
    remote_ref = 'refs/heads/' + branch
    observed = git(repo, 'ls-remote', '--exit-code', remote, remote_ref).decode().strip()
    require(observed == (expected_remote or head) + '\t' + remote_ref, 'remote HEAD mismatch')
    return head


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--work-root', type=Path, required=True)
    parser.add_argument('--mode', choices=sorted(PROMPTS), required=True)
    parser.add_argument('--gate-id', required=True)
    parser.add_argument('--trial-no', required=True)
    parser.add_argument('--package-id')
    parser.add_argument('--check-from', help='Post-commit, before push: exact preflight START_SHA')
    args = parser.parse_args()
    try:
        work = args.work_root.resolve()
        repo = Path(git(work, 'rev-parse', '--show-toplevel').decode().strip())
        root = work.relative_to(repo).as_posix()
        safe_path(root)
        require(re.fullmatch(r'G[0-9]{2}', args.gate_id), 'invalid Gate ID')
        require(re.fullmatch(r'0[1-9]|[1-9][0-9]', args.trial_no), 'invalid Trial')
        prompt = work / '40_operator_workflows' / 'agent_entry_prompts' / PROMPTS[args.mode]
        fixed = assignments(prompt.read_text(encoding='utf-8'))
        require(fixed['WORK_ROOT'] == root and fixed['WORK_DIR_NAME'] == work.name and fixed['WORKFLOW_VERSION'] == VERSION, 'instance identity/version mismatch')
        if args.check_from:
            full_commit(repo, args.check_from)
        current = checkout(repo, fixed['BRANCH_NAME'], fixed['REMOTE_NAME'], fixed['REPOSITORY'], args.check_from)
        entry(repo, current, prompt.relative_to(repo).as_posix())
        identity = dict(workflow_version=VERSION, repository=fixed['REPOSITORY'], branch=fixed['BRANCH_NAME'], work_root=root, run_id=fixed['RUN_ID'], gate_id=args.gate_id)
        start = args.check_from or current
        result = Readiness(repo, start, identity, fixed['ENHANCE_ID'], fixed['ENHANCE_SHORT_ID']).evaluate(args.mode, args.trial_no, args.package_id)
        if args.check_from:
            result['changed_paths'] = check_write_scope(repo, start, current, result['allowed_paths'])
            result['checked_commit'] = current
        print(json.dumps(result, ensure_ascii=False, sort_keys=True))
        print('OVERALL: WRITE_SCOPE_VERIFIED' if args.check_from else 'OVERALL: READY_FOR_AGENT_EXECUTION')
        return 0
    except (AuthorityError, ValueError, OSError, KeyError, TypeError, subprocess.TimeoutExpired) as exc:
        print(f'OVERALL: BLOCKED: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
