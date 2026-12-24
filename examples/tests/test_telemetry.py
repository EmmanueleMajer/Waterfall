import csv
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("telemetry", BASE/"src"/"telemetry.py")
telemetry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(telemetry)

class TelemetryTest(unittest.TestCase):
    def write(self, text):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        p = Path(d.name)/"input.csv"
        p.write_text(text, encoding="utf-8")
        return p

    def test_TEST_001_valid(self):
        self.assertEqual(telemetry.compute(BASE/"data"/"measurements.csv"),
                         {"count":3,"average_c":23.33,"above_30_c":1})

    def test_TEST_002_invalid(self):
        for text in ["wrong,temp\n", "timestamp,temperature_c\n",
                     "timestamp,temperature_c\n2026-01-01,20\n",
                     "timestamp,temperature_c\n2026-01-01T00:00:00Z,nan\n",
                     "timestamp,temperature_c\n2026-01-01T00:00:00Z,20,extra\n",
                     "timestamp,temperature_c\n2026-01-01T00:00:00Z,20\n2026-01-01T01:00:00+01:00,21\n"]:
            with self.subTest(text=text):
                p=self.write(text)
                with self.assertRaises(ValueError):
                    telemetry.compute(p)

    def test_TEST_003_cli(self):
        c=subprocess.run([sys.executable,str(BASE/"src"/"telemetry.py"),str(BASE/"data"/"measurements.csv")],capture_output=True,text=True)
        self.assertEqual(c.returncode,0)
        self.assertIn('"count": 3',c.stdout)
        bad=self.write("bad\n")
        c=subprocess.run([sys.executable,str(BASE/"src"/"telemetry.py"),str(bad)],capture_output=True,text=True)
        self.assertEqual(c.returncode,2)
        self.assertNotIn(str(bad),c.stderr)

    def test_TEST_004_bounded(self):
        start=datetime(2026,1,1,tzinfo=timezone.utc)
        text="timestamp,temperature_c\n"+"".join(f"{(start+timedelta(seconds=i)).isoformat()},20\n" for i in range(10001))
        with self.assertRaisesRegex(ValueError,"record limit exceeded"):
            telemetry.compute(self.write(text))

if __name__=="__main__":
    unittest.main()
