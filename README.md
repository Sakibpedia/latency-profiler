# latency-profiler

Percentiles (p50/p90/p95/p99), mean, max and burst detection over a JSONL log with a `latency` field.

```bash
latency-profiler gateway.jsonl --threshold 1.0 --run 2
```

A burst is reported at each index where at least `--run` consecutive samples exceed the threshold.

As a library: `from latency_profiler import bursts, from_log, percentiles`.

`python -m unittest discover -s tests` — 4 tests. MIT licensed.
