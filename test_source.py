# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
import tempfile
import unittest
import zipfile

from build_source import build


class SourceArchive(unittest.TestCase):
    def fixture(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for name in ("LICENSE", "NOTICE", "requirements.txt", "echo.py"):
            (root / name).write_text("# synthetic")
        return root

    def test_exact_inventory(self):
        root = self.fixture()
        for name in ("echo.jpg", "echo.gif", "echo_long_memory.json", "echo_dreams.json", ".env"):
            (root / name).write_text("excluded")
        with zipfile.ZipFile(build(root)) as z:
            self.assertEqual(z.namelist(), ["echo-0.2.0-source/" + n for n in
                             ("LICENSE", "NOTICE", "echo.py", "requirements.txt")])
            self.assertIsNone(z.testzip())

    def test_identical_contents_across_directories(self):
        self.assertEqual(build(self.fixture()).read_bytes(), build(self.fixture()).read_bytes())

    def test_no_overwrite(self):
        root = self.fixture()
        build(root)
        with self.assertRaises(FileExistsError):
            build(root)

    def test_missing_license(self):
        root = self.fixture()
        (root / "LICENSE").unlink()
        with self.assertRaises(ValueError):
            build(root)

    def test_symlink_refused(self):
        root = self.fixture()
        (root / "echo.py").unlink()
        try:
            (root / "echo.py").symlink_to(root / "NOTICE")
        except OSError:
            self.skipTest("System does not allow symlinks")
        with self.assertRaises(ValueError):
            build(root)
