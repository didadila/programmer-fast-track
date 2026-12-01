"""Regression checks for task discovery and checkpoint recovery."""

import importlib.util
import json
from pathlib import Path
import tempfile
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts' / f'{name}.py')
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


study = module('study')
validator = module('validate')


class LearningTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.directory = Path(self.temporary.name)

    def tearDown(self):
        self.temporary.cleanup()

    def test_cli_record_and_resume(self):
        command = [sys.executable, str(ROOT / 'scripts/study.py')]
        def run(*args):
            result = subprocess.run(command + list(args), check=True, text=True, capture_output=True)
            return json.loads(result.stdout)
        run('init', '--state-dir', str(self.directory))
        run('record', 'frontend-02', '--status', 'seen', '--evidence', '已读乱序场景',
            '--next-action', '预测慢响应', '--state-dir', str(self.directory))
        resumed = run('resume', '--state-dir', str(self.directory))
        self.assertEqual(resumed['records']['frontend-02']['status'], 'seen')
        self.assertEqual(resumed['current'], 'frontend-02')

    def test_all_roles_have_resolvable_content(self):
        self.assertEqual(validator.validate(), {'roles': 11, 'tasks': 66})

    def test_resume_and_reinitialize_preserve_progress(self):
        study.initialize(self.directory)
        study.record(self.directory, 'backend-02', 'explained', '学习者解释了重试结果', '练并发变体')
        state = study.initialize(self.directory)
        self.assertEqual(state['current'], 'backend-02')
        self.assertEqual(state['records']['backend-02']['next_action'], '练并发变体')
        self.assertEqual(len(state['history']), 1)

    def test_review_retains_previous_evidence(self):
        study.initialize(self.directory)
        study.record(self.directory, 'data-02', 'explained', '预测重复事件后总额不变', '测修正事件')
        study.record(self.directory, 'data-02', 'review', '混淆修正与重复事件', '补事件版本')
        state = study.load_state(self.directory)
        self.assertEqual(state['records']['data-02']['status'], 'review')
        self.assertEqual(state['history'][0]['status'], 'explained')

    def test_invalid_task_does_not_modify_checkpoint(self):
        study.initialize(self.directory)
        original = (self.directory / 'state.json').read_bytes()
        with self.assertRaises(ValueError):
            study.record(self.directory, 'missing-99', 'seen', '浏览', '继续')
        self.assertEqual((self.directory / 'state.json').read_bytes(), original)

    def test_empty_evidence_and_unknown_status_rejected(self):
        study.initialize(self.directory)
        for status, evidence in [('verified', ' '), ('passed', '猜测')]:
            with self.assertRaises(ValueError):
                study.record(self.directory, 'qa-01', status, evidence, '继续')

    def test_corruption_is_reported_and_preserved(self):
        study.initialize(self.directory)
        (self.directory / 'state.json').write_text('{broken')
        with self.assertRaises(ValueError):
            study.initialize(self.directory)
        self.assertEqual((self.directory / 'state.json').read_text(), '{broken')

    def test_busy_state_cannot_be_overwritten(self):
        study.initialize(self.directory)
        with study.state_lock(self.directory):
            with self.assertRaises(ValueError):
                study.record(self.directory, 'frontend-01', 'seen', '浏览', '继续')

    def test_private_state_cannot_target_public_resources(self):
        with self.assertRaises(ValueError):
            study.private_directory(str(ROOT / 'references'))
        self.assertEqual(study.private_directory(str(ROOT / '.local' / 'learning')), ROOT / '.local' / 'learning')


if __name__ == '__main__':
    unittest.main()
