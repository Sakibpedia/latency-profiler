"""CLI for latency reports."""

from __future__ import annotations

import argparse
import json

from . import bursts, from_log, percentiles


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="latency-profiler")
    parser.add_argument("log")
    parser.add_argument("--threshold", type=float, default=1.0)
    parser.add_argument("--run", type=int, default=2)
    args = parser.parse_args(argv)
    values = from_log(args.log)
    print(json.dumps({
        "percentiles": percentiles(values),
        "bursts": bursts(values, args.threshold, args.run),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
