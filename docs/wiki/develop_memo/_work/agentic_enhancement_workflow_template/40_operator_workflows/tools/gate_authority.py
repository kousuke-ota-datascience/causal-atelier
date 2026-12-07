"""Gate-local authority identity checks (no Owner authentication or product verdict)."""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path, PurePosixPath


class AuthorityError(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise AuthorityError(message)


def git(repo, *args):
    result = subprocess.run(['git', '-C', str(repo), *args], capture_output=True)
    require(result.returncode == 0, f'git {args[0]} failed')
    return result.stdout


def full_commit(repo, sha):
    require(isinstance(sha, str) and re.fullmatch(r'[0-9a-f]{40}', sha), 'invalid full commit SHA')
    require(git(repo, 'cat-file', '-t', sha).strip() == b'commit', 'not a commit')
    return sha


def ancestor(repo, older, newer):
    require(subprocess.run(['git', '-C', str(repo), 'merge-base', '--is-ancestor', older, newer], capture_output=True).returncode == 0, 'commit ancestry mismatch')


def safe_path(value):
    require(isinstance(value, str) and value and '\\' not in value and not any(ord(c) < 32 for c in value), 'invalid repository path')
    p = PurePosixPath(value)
    require(not p.is_absolute() and str(p) == value and value != '.' and '..' not in p.parts and '.git' not in p.parts, 'noncanonical repository path')
    return value


def entry(repo, commit, path):
    path = safe_path(path)
    raw = git(repo, 'ls-tree', '-z', commit, '--', ':(literal)' + path)
    rows = [r for r in raw.split(b'\0') if r]
    require(len(rows) == 1, f'missing or ambiguous path: {path}')
    meta, name = rows[0].split(b'\t', 1)
    mode, kind, oid = meta.decode('ascii').split()
    require(name.decode('utf-8') == path and (mode, kind) in {('100644', 'blob'), ('100755', 'blob'), ('040000', 'tree')}, f'unsupported tree entry: {path}')
    if kind == 'tree':
        descendants = git(repo, 'ls-tree', '-r', '-z', commit, '--', ':(literal)' + path)
        require(all(row.split(b' ', 1)[0] in {b'100644', b'100755'} for row in descendants.split(b'\0') if row), f'unsupported protected descendant: {path}')
    return mode, kind, oid


def strict_object(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f'duplicate JSON key: {key}')
        obj[key] = value
    return obj


def load_record(repo, commit, path):
    require(entry(repo, commit, path)[1] == 'blob', 'authority is not a regular file')
    try:
        record = json.loads(git(repo, 'show', f'{commit}:{path}'), object_pairs_hook=strict_object)
    except (ValueError, UnicodeError) as exc:
        raise AuthorityError('invalid authority JSON') from exc
    require(isinstance(record, dict), 'authority must be object')
    return record


def covers(root, path, kind):
    return root == path or (kind == 'tree' and path.startswith(root + '/'))


def validate_authority(repo, *, current, record_path, identity, role, trial, package=None,
                       required_paths, candidate=None):
    """Validate trusted operator-selected record at current commit; fail closed.

    Caller must authenticate Owner provenance, derive required_paths from reviewed
    contracts, check branch/worktree/remote and resolve candidate from canonical
    Completion Report. This function verifies neither those facts nor science PASS.
    """
    current = full_commit(repo, current)
    require(isinstance(identity, dict) and set(identity) == {'workflow_version', 'repository', 'branch', 'work_root', 'run_id', 'gate_id'}, 'incomplete identity')
    require(all(isinstance(v, str) and v for v in identity.values()), 'invalid identity values')
    record_path = safe_path(record_path)
    require(record_path == identity['work_root'] + '/10_enhance_instruction/' + identity['gate_id'] + '/05_gate_authority.json', 'noncanonical authority locator')
    require(role in {'single', 'package', 'assembly', 'test', 'repair', 'remediation', 'orchestrator', 'science'}, 'invalid role')
    require(isinstance(trial, str) and re.fullmatch(r'0[1-9]|[1-9][0-9]', trial), 'invalid trial')
    if role == 'package':
        require(isinstance(package, str) and re.fullmatch(r'P(?:0[1-9]|[1-9][0-9])', package), 'invalid package')
    elif role == 'remediation' and package is not None:
        require(isinstance(package, str) and re.fullmatch(r'R(?:0[1-9]|[1-9][0-9])', package), 'invalid remediation package')
    else:
        require(package is None, 'unexpected package')
    record = load_record(repo, current, record_path)
    require(type(record.get('schema_version')) is int and record['schema_version'] == 1, 'unsupported authority schema')
    require(all(isinstance(v, str) and v and record.get(k) == v for k, v in identity.items()), 'authority identity mismatch')
    require(re.fullmatch(r'G[0-9]{2}', identity['gate_id']), 'invalid gate')
    approvals, sets, grants = (record.get(k) for k in ('approvals', 'protected_sets', 'grants'))
    require(isinstance(approvals, dict) and isinstance(sets, dict) and isinstance(grants, list), 'invalid authority collections')
    require(all(isinstance(g, dict) for g in grants), 'invalid grant')
    matches = [g for g in grants if (g.get('role'), g.get('trial'), g.get('package')) == (role, trial, package)]
    require(len(matches) == 1 and matches[0].get('state') == 'ACTIVE', 'missing, ambiguous or inactive role grant')
    grant = matches[0]

    def approval(key):
        require(isinstance(key, str) and isinstance(approvals.get(key), dict), 'missing approval')
        a = approvals[key]
        require(a.get('decision') == 'APPROVED', 'approval not effective')
        baseline = full_commit(repo, a.get('target_commit'))
        decision = full_commit(repo, a.get('decision_commit'))
        ancestor(repo, baseline, decision)
        ancestor(repo, decision, current)
        decision_path = safe_path(a.get('decision_path'))
        require(decision_path != record_path and entry(repo, decision, decision_path)[1] == 'blob', 'invalid decision evidence')
        return baseline

    approval(grant.get('approval_id'))
    ids = grant.get('protected_sets')
    require(isinstance(ids, list) and ids and all(isinstance(i, str) for i in ids) and len(set(ids)) == len(ids), 'invalid protected set selection')
    policy = grant.get('candidate_policy')
    if role in {'test', 'repair', 'science'}:
        candidate = full_commit(repo, candidate)
        ancestor(repo, candidate, current)
        require(policy == 'COMPLETION_REPORT' or policy == candidate, 'candidate not granted')
        if role == 'science':
            require(policy == candidate, 'science grant must pin candidate')
            registration = safe_path(grant.get('registration_path'))
            registration_commit = full_commit(repo, grant.get('registration_commit'))
            ancestor(repo, registration_commit, current)
            registered = entry(repo, registration_commit, registration)
            require(registered[1] == 'blob', 'registration must be a regular file')
            require(bool(git(repo, 'show', f'{registration_commit}:{registration}').strip()), 'empty registration')
            require(registered == entry(repo, current, registration), 'registration changed')
    else:
        require(policy == 'NONE' and candidate is None, 'unexpected candidate policy')
    roots = []
    for key in ids:
        require(isinstance(sets.get(key), dict), 'missing protected set')
        spec = sets[key]
        source = full_commit(repo, spec.get('source_commit'))
        require(approval(spec.get('approval_id')) == source, 'protected set not bound to approval target')
        ancestor(repo, source, current)
        paths = spec.get('paths')
        require(isinstance(paths, list) and paths, 'empty protected set')
        for path in paths:
            path = safe_path(path)
            before = entry(repo, source, path)
            require(not covers(path, record_path, before[1]), 'authority cannot freeze itself')
            require(before == entry(repo, current, path), f'protected content changed: {path}')
            if candidate is not None:
                require(before == entry(repo, candidate, path), f'candidate protected content mismatch: {path}')
            roots.append((path, before[1]))
    require(isinstance(required_paths, (list, tuple)) and required_paths, 'required protected roots not supplied')
    for path in required_paths:
        safe_path(path)
        require(any(covers(root, path, kind) for root, kind in roots), f'uncovered required path: {path}')
        entry(repo, current, path)
    allowed = grant.get('allowed_paths')
    require(isinstance(allowed, list), 'missing allowed change paths')
    for path in allowed:
        safe_path(path.removesuffix('/') if isinstance(path, str) else path)
    return {'approval_id': grant['approval_id'], 'protected_sets': ids, 'current': current,
            'candidate': candidate, 'allowed_paths': allowed}
