#!/usr/bin/env python3
"""Materialize one versioned prompt set; never silently replace an existing instance."""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

from validate_agent_execution_readiness import FIXED, PROMPTS, VERSION, assignments

README = 'README_40_agent_entry_prompts.md'
TOOLS = ('gate_authority.py', 'workflow_evidence.py', 'workflow_metadata.py',
         'validate_agent_execution_readiness.py', 'instantiate_agent_entry_prompts.py')


def materialize(template, work, values, enable_repair=False):
    template, work = template.resolve(), work.resolve()
    if template == work:
        raise ValueError('cannot instantiate in template root')
    if set(values) != set(FIXED) or any(not v or re.search(r'[\r\n{}]', v) for v in values.values()):
        raise ValueError('missing or invalid fixed value')
    if values['WORKFLOW_VERSION'] != VERSION or values['WORK_DIR_NAME'] != work.name:
        raise ValueError('instance version or directory identity mismatch')
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', values['REPOSITORY']):
        raise ValueError('invalid repository identity')
    repo = Path(subprocess.check_output(['git', '-C', str(work), 'rev-parse', '--show-toplevel'], text=True).strip())
    if work.relative_to(repo).as_posix() != values['WORK_ROOT']:
        raise ValueError('WORK_ROOT must be repository-relative')
    src = template / '40_operator_workflows/agent_entry_prompts'
    dst = work / '40_operator_workflows/agent_entry_prompts'
    wanted = set(PROMPTS.values()) | {README, '00_variable_conventions.md'}
    repair = PROMPTS['repair']
    if not enable_repair:
        wanted.remove(repair)
    plan = {}
    for name in sorted(wanted):
        raw = (src / name).read_text(encoding='utf-8')
        body = raw
        for key, value in values.items():
            body = body.replace('{{' + key + '}}', value)
        if any('{{' + key + '}}' in body for key in FIXED):
            raise ValueError('unresolved fixed placeholder: ' + name)
        if name in PROMPTS.values() and assignments(body) != values:
            raise ValueError('invalid prompt assignments: ' + name)
        path = dst / name
        if path.exists() and path.read_text(encoding='utf-8') not in {raw, body}:
            raise ValueError('refusing to overwrite instance prompt: ' + name)
        plan[path] = body
    disabled = dst / repair
    if not enable_repair and disabled.exists() and disabled.read_text(encoding='utf-8') != (src / repair).read_text(encoding='utf-8'):
        raise ValueError('existing repair instance requires explicit migration')
    if dst.exists() and any(p.name not in wanted | {repair} for p in dst.iterdir() if p.is_file()):
        raise ValueError('unexpected prompt inventory')
    for name in TOOLS:
        raw = (template / '40_operator_workflows/tools' / name).read_text(encoding='utf-8')
        path = work / '40_operator_workflows/tools' / name
        if path.exists() and path.read_text(encoding='utf-8') != raw:
            raise ValueError('refusing to replace existing tool version: ' + name)
        plan[path] = raw
    for path, body in plan.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding='utf-8')
    if not enable_repair and disabled.exists():
        disabled.unlink()
    return dst


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--template-root', required=True, type=Path)
    parser.add_argument('--work-root', required=True, type=Path)
    for key in FIXED:
        if key not in {'WORK_ROOT', 'WORKFLOW_VERSION'}:
            parser.add_argument('--' + key.lower().replace('_', '-'), required=True)
    parser.add_argument('--enable-test-repair', action='store_true')
    args = parser.parse_args()
    try:
        work = args.work_root.resolve()
        repo = Path(subprocess.check_output(['git', '-C', str(work), 'rev-parse', '--show-toplevel'], text=True).strip())
        values = {key: getattr(args, key.lower()) for key in FIXED if key not in {'WORK_ROOT', 'WORKFLOW_VERSION'}}
        values.update(WORK_ROOT=work.relative_to(repo).as_posix(), WORKFLOW_VERSION=VERSION)
        print(materialize(args.template_root, work, values, args.enable_test_repair))
        return 0
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f'BLOCKED_INSTANCE_MATERIALIZATION: {exc}')
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
