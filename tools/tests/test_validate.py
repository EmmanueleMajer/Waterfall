"""Regression tests for the offline validator's repository boundary."""
import csv
import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("waterfall_validator", SOURCE / "tools/validate.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

class ValidatorBoundaryTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.outer = Path(self.temp.name)
        self.root = self.outer / "repo"
        shutil.copytree(SOURCE, self.root,
                        ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))

    def test_clean_repository(self):
        errors, count = validator.validate(self.root)
        self.assertEqual(errors, [])
        self.assertGreater(count, 0)

    def _nested_manifest(self):
        path = self.root / "examples/evidence/SHA256SUMS.txt"
        path.write_text("synthetic nested artifact\n", encoding="utf-8")
        return path

    def _record_nested_manifest(self, path):
        digest = validator.digest(path)
        relative = path.relative_to(self.root).as_posix()
        with (self.root / "SHA256SUMS.txt").open("a", encoding="utf-8") as manifest:
            manifest.write(f"{digest}  {relative}\n")
        return relative

    def test_unlisted_nested_manifest_refused(self):
        self._nested_manifest()
        errors, _ = validator.validate(self.root)
        self.assertIn("manifest inventory differs", errors)

    def test_listed_nested_manifest_missing(self):
        path = self._nested_manifest()
        self._record_nested_manifest(path)
        errors, _ = validator.validate(self.root)
        self.assertEqual(errors, [])
        path.unlink()
        errors, _ = validator.validate(self.root)
        self.assertIn("manifest inventory differs", errors)

    def test_listed_nested_manifest_hash_mismatch(self):
        path = self._nested_manifest()
        relative = self._record_nested_manifest(path)
        errors, _ = validator.validate(self.root)
        self.assertEqual(errors, [])
        path.write_text("changed synthetic nested artifact\n", encoding="utf-8")
        errors, _ = validator.validate(self.root)
        self.assertIn("hash mismatch: " + relative, errors)

    def test_external_file_symlink_refused(self):
        outside = self.outer / "outside.txt"
        outside.write_text("synthetic sentinel", encoding="utf-8")
        try:
            (self.root / "external.txt").symlink_to(outside)
        except (OSError, NotImplementedError):
            self.skipTest("symlink creation unavailable")
        errors, count = validator.validate(self.root)
        self.assertIn("symbolic link not permitted: external.txt", errors)
        self.assertEqual(count, 0)

    def test_directory_symlink_refused(self):
        outside = self.outer / "outside"
        outside.mkdir()
        try:
            (self.root / "external").symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("symlink creation unavailable")
        errors, count = validator.validate(self.root)
        self.assertIn("symbolic link not permitted: external", errors)
        self.assertEqual(count, 0)

    def test_external_evidence_not_read(self):
        outside = self.outer / "external-evidence.txt"
        outside.write_text("synthetic sentinel", encoding="utf-8")
        trace = self.root / "examples/design/trace.csv"
        with trace.open(newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            rows = list(reader)
            fields = reader.fieldnames
        rows[0]["evidence_path"] = "../external-evidence.txt"
        rows[0]["status"] = "ACEITO"
        with trace.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        old_read_text = Path.read_text
        def guarded_read_text(path, *args, **kwargs):
            if path.resolve() == outside.resolve():
                self.fail("attempted reading evidence outside repository")
            return old_read_text(path, *args, **kwargs)
        with patch.object(Path, "read_text", guarded_read_text):
            errors, _ = validator.validate(self.root)
        self.assertIn("trace evidence missing or outside repository", errors)

if __name__ == "__main__":
    unittest.main()
