"""Fail-closed tests for documentation output and process diagnostics."""
import importlib.util
import os
from pathlib import Path
import sys
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("build_docs", Path(__file__).resolve().parents[1] / "scripts/build_docs.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)

class Validation(unittest.TestCase):
    def test_relative_executable_resolved_before_staging(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as tmp:
            path = Path(tmp) / "tool"
            path.write_text("#!/bin/sh\nexit 0\n")
            path.chmod(0o755)
            relative = os.path.relpath(path)
            self.assertEqual(builder.resolve_executable(relative), str(path.resolve()))

    def test_existing_directory_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                builder.build(Path(tmp), {"documents": []}, Path(tmp), "", "")
    def test_invalid_pdf_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "file.pdf"
            path.write_bytes(b"not a pdf")
            with self.assertRaises(ValueError):
                builder.validate_pdf(path)
    def test_unsafe_path_rejected(self):
        with self.assertRaises(ValueError):
            builder.safe_relative("../escape")
    def test_process_status_even_with_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(RuntimeError):
                builder.run([sys.executable, "-c", "print('generated'); raise SystemExit(1)"],
                            Path(tmp), None, Path(tmp) / "log")
    def test_missing_overlay_fails_before_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.w").write_text("@* A.")
            inventory = {"documents": [{"id": "a", "source": "a.w", "output": "a.pdf", "change": "missing.ch"}]}
            with self.assertRaisesRegex(ValueError, "invalid documentation change file"):
                builder.build(root, inventory, root / "output", "", "")
            self.assertFalse((root / "output").exists())

    def test_diagnostics_include_exact_message(self):
        with self.assertRaisesRegex(RuntimeError, "too wide"):
            builder.reject_diagnostics("Overfull \\hbox (9pt too wide)", "tex.log")

    def test_unexpected_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(RuntimeError):
                builder.run([sys.executable, "-c", "print('LaTeX Warning: example')"],
                            Path(tmp), None, Path(tmp) / "log")

if __name__ == "__main__":
    unittest.main()
