import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "src" / "main.py"


class SensorDemoCLITests(unittest.TestCase):
    def run_demo(self, directory, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            cwd=directory,
            env={**os.environ, "MPLBACKEND": "Agg"},
            capture_output=True,
            text=True,
            timeout=10,
        )

    def assert_demo_output(self, args, summary, output_name="anomalies.png"):
        with tempfile.TemporaryDirectory() as directory:
            result = self.run_demo(directory, *args)
            output = (Path(directory) / output_name).resolve()
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, f"{summary}\nPlot saved to {output}\n")
            self.assertEqual(result.stderr, "")
            self.assertTrue(output.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))
            self.assertEqual(list(output.parent.iterdir()), [output])

    def test_default_threshold(self):
        self.assert_demo_output((), "Detected 2 anomalies at indexes: [25, 72]")

    def test_custom_threshold(self):
        self.assert_demo_output(("--threshold", "10"), "Detected 0 anomalies at indexes: []")

    def test_custom_plot_path(self):
        self.assert_demo_output(
            ("--output", "custom.png"),
            "Detected 2 anomalies at indexes: [25, 72]",
            output_name="custom.png",
        )

    def test_custom_plot_path_does_not_overwrite_existing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "custom.png"
            output.write_bytes(b"existing file")
            result = self.run_demo(directory, "--output", output.name)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(result.stdout, "")
            self.assertEqual(result.stderr, "main.py: output already exists: custom.png\n")
            self.assertEqual(output.read_bytes(), b"existing file")
            self.assertEqual(list(Path(directory).iterdir()), [output])

    def test_rejects_invalid_thresholds_before_writing_plot(self):
        for threshold in ("0", "-1", "nan", "inf", "invalid"):
            with self.subTest(threshold=threshold), tempfile.TemporaryDirectory() as directory:
                result = self.run_demo(directory, "--threshold", threshold)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertEqual(
                    result.stderr,
                    "usage: main.py [-h] [--threshold THRESHOLD] [--output PATH]\n"
                    "main.py: error: argument --threshold: must be a finite positive number\n",
                )
                self.assertEqual(list(Path(directory).iterdir()), [])
