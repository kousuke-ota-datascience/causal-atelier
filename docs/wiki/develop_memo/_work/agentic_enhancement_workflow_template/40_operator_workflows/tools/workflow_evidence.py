"""Canonical evidence resolution for the authority-aware readiness candidate."""
from __future__ import annotations

import re
from gate_authority import ancestor, entry, full_commit, git, require, safe_path


def header(repo, commit, path):
    require(entry(repo, commit, path)[1] == 'blob', 'report must be regular file')
    text = git(repo, 'show', f'{commit}:{path}').decode('utf-8')
    fields = {}
    for line in text.splitlines():
        if line.startswith('## '):
            break
        match = re.fullmatch(r'- ([A-Za-z][A-Za-z0-9 /_-]*):[ \t]*(.*)', line)
        if match:
            key, value = match.groups()
            require(key.casefold() not in {k.casefold() for k in fields}, f'duplicate report header: {key}')
            require(bool(value.strip()) and '{{' not in value, f'empty or unresolved report header: {key}')
            fields[key] = value.strip()
    return fields


def scope_identity(fields, identity, trial):
    for key, expected in [('Run ID', identity['run_id']), ('Gate', identity['gate_id']), ('Trial', trial)]:
        require(fields.get(key) == expected, f'report {key} mismatch')


def report_path(identity, trial, short_id, kind, package=None):
    require(re.fullmatch(r'[A-Za-z0-9-]+', short_id), 'invalid enhancement short ID')
    require(re.fullmatch(r'0[1-9]|[1-9][0-9]', trial), 'invalid trial')
    root = safe_path(identity['work_root'])
    gate = identity['gate_id']
    require(re.fullmatch(r'G[0-9]{2}', gate), 'invalid gate')
    if kind in {'package', 'checkpoint'}:
        require(isinstance(package, str) and re.fullmatch(r'P(?:0[1-9]|[1-9][0-9])', package), 'invalid package')
        suffix = '__status.md' if kind == 'package' else '_implementation_checkpoint_report.md'
        return f'{root}/20_implementation_reports/{gate}/Trial{trial}/packages/{short_id}-{gate}_{trial}_{package}{suffix}'
    if kind == 'completion':
        return f'{root}/20_implementation_reports/{gate}/Trial{trial}/{short_id}-{gate}_{trial}__implementation_completion.md'
    require(kind == 'decision', 'invalid report kind')
    enh = identity.get('enhance_id', '')
    require(re.fullmatch(r'[A-Za-z0-9-]+', enh), 'invalid enhancement ID')
    return f'{root}/30_test_report/{gate}/Trial{trial}/{enh}-{gate}_{trial}__999_gate_decision.md'


def package_checkpoint(repo, current, identity, trial, short_id, package):
    path = report_path(identity, trial, short_id, 'package', package)
    fields = header(repo, current, path)
    scope_identity(fields, identity, trial)
    require(fields.get('Package') == package and fields.get('State') == 'PACKAGE_COMPLETE', 'package not complete')
    checkpoint = full_commit(repo, fields.get('Implementation checkpoint SHA'))
    ancestor(repo, checkpoint, current)
    detail = header(repo, current, report_path(identity, trial, short_id, 'checkpoint', package))
    scope_identity(detail, identity, trial)
    require(detail.get('Package') == package and detail.get('Package status') == 'PACKAGE_COMPLETE', 'checkpoint report not complete')
    require(detail.get('Implementation checkpoint SHA') == checkpoint, 'checkpoint report identity mismatch')
    return checkpoint


def completion_candidate(repo, current, identity, trial, short_id):
    path = report_path(identity, trial, short_id, 'completion')
    fields = header(repo, current, path)
    scope_identity(fields, identity, trial)
    require(fields.get('Status') == 'READY_FOR_TEST', 'candidate not ready')
    candidate = full_commit(repo, fields.get('Fixed Trial Candidate SHA'))
    ancestor(repo, candidate, current)
    return candidate


def decision_candidate(repo, current, identity, trial, short_id, verification_path):
    """Validate an explicitly selected decision, not just its PASS label.

    Caller must resolve the effective upstream Trial and independently reviewed
    guarantee closure, and verify independent decision provenance.
    """
    path = report_path(identity, trial, short_id, 'decision')
    fields = header(repo, current, path)
    scope_identity(fields, identity, trial)
    require(fields.get('Gate decision') == 'PASS', 'upstream gate not PASS')
    candidate = completion_candidate(repo, current, identity, trial, short_id)
    require(fields.get('Fixed Trial Candidate SHA') == candidate and fields.get('Tested Repository State') == candidate, 'decision candidate mismatch')
    frozen = full_commit(repo, fields.get('Verification contract SHA'))
    ancestor(repo, frozen, current)
    require(entry(repo, frozen, verification_path) == entry(repo, current, verification_path), 'upstream verification contract changed')
    require(entry(repo, frozen, verification_path) == entry(repo, candidate, verification_path), 'upstream candidate contract mismatch')
    return candidate


def changed_paths(repo, baseline, current):
    baseline = full_commit(repo, baseline)
    current = full_commit(repo, current)
    ancestor(repo, baseline, current)
    raw = git(repo, 'diff', '--name-only', '-z', '--no-renames', baseline, current, '--')
    return [safe_path(x.decode('utf-8')) for x in raw.split(b'\0') if x]


def check_write_scope(repo, baseline, current, allowed):
    """Compare tracked content only. Caller separately verifies clean worktree.

    Directory prefixes require trailing slash; other paths are exact. A deletion
    and addition in a rename are checked separately. Allowlist must come from a
    trusted grant, not the executing agent.
    """
    require(isinstance(allowed, list), 'invalid allowed scope')
    for path in allowed:
        safe_path(path.removesuffix('/') if isinstance(path, str) else path)
    baseline = full_commit(repo, baseline)
    current = full_commit(repo, current)
    ancestor(repo, baseline, current)
    commits = git(repo, 'rev-list', '--reverse', '--parents', f'{baseline}..{current}').decode().splitlines()
    parent = baseline
    touched = set()
    for row in commits:
        fields = row.split()
        require(len(fields) == 2 and fields[1] == parent, 'nonlinear execution history; re-evaluate scope')
        touched.update(changed_paths(repo, parent, fields[0]))
        parent = fields[0]
    require(parent == current, 'execution history mismatch')
    delta = sorted(touched)
    outside = [p for p in delta if not any(p == a or (a.endswith('/') and p.startswith(a)) for a in allowed)]
    require(not outside, 'changes outside permitted scope: ' + ', '.join(outside))
    return delta


def check_guarantee_identity(repo, candidate, current, guarantee_paths):
    require(isinstance(guarantee_paths, (list, tuple)) and guarantee_paths, 'missing upstream guarantee closure')
    ancestor(repo, full_commit(repo, candidate), full_commit(repo, current))
    for path in guarantee_paths:
        require(entry(repo, candidate, path) == entry(repo, current, path), f'upstream guarantee content changed: {path}')
