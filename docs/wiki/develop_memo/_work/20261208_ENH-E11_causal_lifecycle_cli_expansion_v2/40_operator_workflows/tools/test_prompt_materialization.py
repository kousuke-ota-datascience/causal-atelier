import subprocess
import tempfile
import unittest
from pathlib import Path

from instantiate_agent_entry_prompts import README, TOOLS, materialize
from validate_agent_execution_readiness import FIXED, PROMPTS, VERSION, assignments


class MaterializationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        subprocess.run(['git', 'init', '-q', str(self.repo)], check=True)
        self.template = self.repo / 'template'
        self.work = self.repo / 'work'
        self.work.mkdir()
        self.src = self.template / '40_operator_workflows/agent_entry_prompts'
        self.src.mkdir(parents=True)
        for name in set(PROMPTS.values()) | {README, '00_variable_conventions.md'}:
            (self.src/name).write_text('\n'.join(k+'={{'+k+'}}' for k in FIXED)+'\nGATE_ID={{GATE_ID}}\n')
        tools = self.template / '40_operator_workflows/tools'
        tools.mkdir()
        for name in TOOLS:
            (tools/name).write_text('# fixture tool\n')
        self.values = dict(PROJECT_NAME='X', ENHANCE_ID='ENH-X', ENHANCE_SHORT_ID='X', BRANCH_NAME='fixture', REMOTE_NAME='origin', WORK_ROOT='work', WORK_DIR_NAME='work', REPOSITORY='fixture/repo', RUN_ID='R1', WORKFLOW_VERSION=VERSION)

    def test_default_excludes_repair(self):
        dst = materialize(self.template, self.work, self.values)
        self.assertFalse((dst/PROMPTS['repair']).exists())
        self.assertEqual(assignments((dst/PROMPTS['single']).read_text()), self.values)
        self.assertIn('{{GATE_ID}}', (dst/PROMPTS['single']).read_text())
        materialize(self.template, self.work, self.values)

    def test_conditional_repair(self):
        dst = materialize(self.template, self.work, self.values, True)
        self.assertTrue((dst/PROMPTS['repair']).exists())
        with self.assertRaises(ValueError): materialize(self.template, self.work, self.values)

    def test_copied_skeleton_excluded(self):
        dst = self.work / '40_operator_workflows/agent_entry_prompts'
        dst.mkdir(parents=True)
        (dst/PROMPTS['repair']).write_text((self.src/PROMPTS['repair']).read_text())
        materialize(self.template, self.work, self.values)
        self.assertFalse((dst/PROMPTS['repair']).exists())

    def test_refuses_overwrite(self):
        dst = materialize(self.template, self.work, self.values)
        (dst/PROMPTS['package']).write_text('existing instance')
        with self.assertRaises(ValueError): materialize(self.template, self.work, self.values)

    def test_wrong_root(self):
        with self.assertRaises(ValueError): materialize(self.template, self.work, dict(self.values, WORK_ROOT='other'))


if __name__ == '__main__':
    unittest.main()
