import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('updates', Path(__file__).parents[1] / 'scripts/check_component_updates.py')
updates = importlib.util.module_from_spec(spec)
spec.loader.exec_module(updates)


class CatalogUpdateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source, self.state, self.index = [self.root / x for x in ('source.json', 'state.json', 'index.json')]
        self.initial = {'revision': 'r1', 'components': [{'id': 'card', 'version': '1', 'api': {'props': ['title']}}, {'id': 'old', 'version': '1'}]}
        self.save(self.initial)
        updates.check(str(self.source), self.state, initialize=True)

    def save(self, value):
        self.source.write_text(json.dumps(value))

    def test_changes_and_notice_do_not_apply_code_or_advance_baseline(self):
        self.save({'revision': 'r2', 'components': [{'id': 'card', 'version': '2', 'api': {'props': ['title', 'subtitle']}}, {'id': 'new', 'version': '1'}]})
        result = updates.check(str(self.source), self.state, usage={'card': ['pages/home.vue']})
        self.assertEqual(result['added'], ['new'])
        self.assertEqual(result['removed'], ['old'])
        self.assertIn('api', result['changed'][0]['fields'])
        self.assertEqual(result['affectedConsumers']['card'], ['pages/home.vue'])
        self.assertFalse(result['consumerCodeApplied'])
        self.assertEqual(json.loads(self.state.read_text())['baseline']['revision'], 'r1')
        self.assertFalse(updates.check(str(self.source), self.state)['newNotice'])

    def test_sync_is_repeatable_and_advances_only_catalog(self):
        self.save({'revision': 'r2', 'components': [{'id': 'card', 'version': '2'}]})
        result = updates.check(str(self.source), self.state, index_path=self.index)
        self.assertTrue(result['catalogSynced'])
        self.assertFalse(result['consumerCodeApplied'])
        self.assertEqual(json.loads(self.index.read_text())['revision'], 'r2')
        self.assertEqual(updates.check(str(self.source), self.state)['status'], 'unchanged')

    def test_duplicate_or_failed_fetch_preserves_state(self):
        before = self.state.read_bytes()
        self.save({'revision': 'bad', 'components': [{'id': 'x', 'version': '1'}, {'id': 'x', 'version': '2'}]})
        with self.assertRaises(ValueError):
            updates.check(str(self.source), self.state, index_path=self.index)
        self.assertEqual(self.state.read_bytes(), before)
        with patch.object(updates, 'read_json', side_effect=OSError('offline')):
            with self.assertRaises(OSError):
                updates.check(str(self.source), self.state)
        self.assertEqual(self.state.read_bytes(), before)

    def test_failed_index_write_does_not_advance_baseline(self):
        self.save({'revision': 'r2', 'components': []})
        before = self.state.read_bytes()
        with patch.object(updates, 'write_atomic', side_effect=OSError('disk full')):
            with self.assertRaises(OSError):
                updates.check(str(self.source), self.state, index_path=self.index)
        self.assertEqual(self.state.read_bytes(), before)

    def test_component_reordering_is_not_a_change(self):
        self.save({**self.initial, 'components': list(reversed(self.initial['components']))})
        self.assertEqual(updates.check(str(self.source), self.state)['status'], 'unchanged')

    def test_watch_retries_after_error_without_duplicate_error_notices(self):
        import io
        import contextlib
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch('sys.argv', ['check', '--source', str(self.source), '--state', str(self.state), '--watch']), \
             patch.object(updates, 'check', side_effect=[OSError('offline'), OSError('offline')]), \
             patch.object(updates.time, 'sleep', side_effect=[None, KeyboardInterrupt]), \
             contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            self.assertEqual(updates.main(), 0)
        self.assertEqual(stderr.getvalue().count('offline'), 1)

    def test_null_field_change_and_theme_affect_known_consumers(self):
        current = {**self.initial, 'revision': 'r2', 'themeRevision': 'dark-v2',
                   'components': [{**self.initial['components'][0], 'newField': None}, self.initial['components'][1]]}
        self.save(current)
        result = updates.check(str(self.source), self.state, usage={'old': ['pages/old.vue']})
        self.assertIn('newField', result['changed'][0]['fields'])
        self.assertEqual(result['affectedConsumers']['old'], ['pages/old.vue'])

    def test_output_cannot_overwrite_source_and_state_source_is_scoped(self):
        with self.assertRaises(ValueError):
            updates.check(str(self.source), self.source, index_path=self.index)
        other = self.root / 'other.json'
        other.write_text(self.source.read_text())
        with self.assertRaises(ValueError):
            updates.check(str(other), self.state)
        with self.assertRaises(ValueError):
            updates.check(str(self.source), self.state, initialize=True)


if __name__ == '__main__':
    unittest.main()
