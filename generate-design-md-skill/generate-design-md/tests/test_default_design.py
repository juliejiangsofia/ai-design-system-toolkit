import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('default_design', ROOT / 'scripts/build_default_design.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class DefaultDesignTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / 'assets/default-design/tokens.json').read_text())

    def test_transparent_colors_keep_alpha(self):
        value = {'colorSpace': 'srgb', 'components': [15/255, 15/255, 15/255], 'alpha': .08, 'hex': '#0F0F0F'}
        r, g, b, a = module.rgba(module.literal(value))
        self.assertEqual((r, g, b), (15, 15, 15))
        self.assertAlmostEqual(a, .08)

    def test_missing_and_cyclic_aliases_fail(self):
        first = next(iter(self.data['colorTokens']))
        for value in ['{does.not.exist}', '{' + first + '}']:
            with self.subTest(value=value), tempfile.TemporaryDirectory() as tmp:
                data = copy.deepcopy(self.data)
                data['colorTokens'][first]['value'] = value
                with self.assertRaisesRegex(ValueError, 'Missing|cyclic'):
                    module.build(data, Path(tmp))

    def test_missing_dark_role_fails(self):
        self.data['darkColors'].pop(next(iter(self.data['darkColors'])))
        with tempfile.TemporaryDirectory() as tmp, self.assertRaisesRegex(ValueError, 'dark value'):
            module.build(self.data, Path(tmp))

    def test_duplicate_css_name_fails(self):
        items = list(self.data['colorTokens'].values())
        items[1]['css'] = items[0]['css']
        with tempfile.TemporaryDirectory() as tmp, self.assertRaisesRegex(ValueError, 'Duplicate'):
            module.build(self.data, Path(tmp))

    def test_generation_is_repeatable_without_mutating_source(self):
        before = copy.deepcopy(self.data)
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            module.build(self.data, output)
            first = {p.name: p.read_bytes() for p in output.iterdir()}
            module.build(self.data, output)
            self.assertEqual(first, {p.name: p.read_bytes() for p in output.iterdir()})
        self.assertEqual(before, self.data)

    def test_export_carries_its_editable_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, str(ROOT / 'scripts/build_default_design.py'), '--output-dir', tmp], check=True, capture_output=True)
            exported = json.loads((Path(tmp) / 'tokens.json').read_text())
            self.assertEqual(exported, self.data)
            self.assertEqual({p.name for p in Path(tmp).iterdir()}, {'DESIGN.md', 'tokens.json', 'theme.css', 'element-plus.css'})


if __name__ == '__main__':
    unittest.main()
