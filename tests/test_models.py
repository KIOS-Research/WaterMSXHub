"""Run with: python -m unittest discover tests"""
import hashlib
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# The package is in src/ itself, so its name has to be given here.
spec = importlib.util.spec_from_file_location("water_msx_hub", ROOT / "src" / "__init__.py")
sys.modules["water_msx_hub"] = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sys.modules["water_msx_hub"])

from water_msx_hub import list_models, load  # noqa: E402


class TestModels(unittest.TestCase):
    def test_files(self):
        self.assertTrue(list_models())
        for model_id in list_models():
            with self.subTest(model_id):
                model = load(model_id)
                paths = {p.name: p for p in [model.msx, *model.msx_variants, model.inp] if p}
                self.assertEqual(set(paths), {f["name"] for f in model.info["files"]})
                for f in model.info["files"]:
                    self.assertEqual(hashlib.sha256(paths[f["name"]].read_bytes()).hexdigest(), f["sha256"])

    def test_copy(self):
        with tempfile.TemporaryDirectory() as tmp:
            files = load("arsenic-net3").copy(tmp)
            self.assertTrue(all(f.is_file() for f in files))
            with self.assertRaises(FileExistsError):
                load("arsenic-net3").copy(tmp)

    def test_model_without_network(self):
        self.assertIsNone(load("lead-dissolution").inp)

    def test_unknown_model(self):
        with self.assertRaises(ValueError):
            load("unknown")

    def test_website_has_every_model(self):
        pages = sorted(p.stem for p in (ROOT / "docs" / "models").glob("*.html"))
        self.assertEqual(pages, list_models())


if __name__ == "__main__":
    unittest.main()
