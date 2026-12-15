import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.build import ROOT, build


class NotebookTests(unittest.TestCase):
    def test_examples(self):
        with TemporaryDirectory() as tmp:
            for config in sorted((ROOT / "examples").glob("*.json")):
                output = Path(tmp) / config.stem
                build(config, output)
                html = (output / "index.html").read_text(encoding="utf-8")
                for index, kind in enumerate(("home", "projects", "academic", "contact"), 1):
                    self.assertIn(f'href="#{kind}-{index}"', html)
                    self.assertIn(f'id="{kind}-{index}"', html)
                for asset in ("style.css", "tabs.js"):
                    self.assertTrue((output / asset).is_file())
                with self.assertRaises(FileExistsError):
                    build(config, output)

    def test_escaped_copy_and_scoped_assets(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = json.loads((ROOT / "examples/rose.json").read_text())
            data["title"] = "<draft>"
            entry = data["sections"][0]["entries"][0]
            entry.update(image="../private.png", alt="Illustration")
            config = root / "config.json"
            config.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                build(config, root / "out")
            self.assertFalse((root / "out").exists())
            entry["image"] = "art.png"
            (root / "art.png").write_bytes(b"fixture")
            config.write_text(json.dumps(data))
            build(config, root / "out")
            self.assertIn("&lt;draft&gt;", (root / "out/index.html").read_text())
            self.assertEqual((root / "out/art-1-0.png").read_bytes(), b"fixture")
