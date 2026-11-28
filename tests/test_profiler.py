import json
import tempfile
import unittest
from pathlib import Path

from latency_profiler import bursts, from_log, percentiles
from latency_profiler.cli import main


class ProfilerTests(unittest.TestCase):
    def test_percentiles(self):
        result = percentiles([0.1, 0.2, 0.3, 0.4])
        self.assertEqual(result["count"], 4)
        self.assertEqual(result["p50"], 0.3)
        self.assertEqual(result["max"], 0.4)

    def test_empty(self):
        self.assertEqual(percentiles([]), {})

    def test_bursts(self):
        self.assertEqual(bursts([0.1, 2.0, 3.0, 0.1], threshold=1, run=2), [2])

    def test_from_log_and_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "log.jsonl"
            path.write_text("\n".join(json.dumps({"latency": v}) for v in (0.1, 0.5)), encoding="utf-8")
            self.assertEqual(from_log(path), [0.1, 0.5])
            self.assertEqual(main([str(path)]), 0)


if __name__ == "__main__":
    unittest.main()
