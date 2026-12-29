"""Check a continuous sequence of measured wall-clock frame intervals."""
import argparse
import csv
import json
import math
import sys


def measure(rows, minimum_fps, p99_ms, maximum_ms, minimum_seconds, maximum_fps=None):
    limits = minimum_fps, p99_ms, maximum_ms, minimum_seconds
    if not all(math.isfinite(x) and x > 0 for x in limits) or maximum_ms < p99_ms:
        raise ValueError("invalid timing limits")
    if maximum_fps is not None and (not math.isfinite(maximum_fps) or maximum_fps < minimum_fps):
        raise ValueError("invalid frame rate range")
    intervals = []
    first = previous = None
    for index, row in enumerate(rows, 1):
        start, end = int(row["previous_us"]), int(row["post_us"])
        if int(row["frame"]) != index or start < 0 or end <= start:
            raise ValueError(f"invalid interval at frame {index}")
        if first is None:
            first = start
        elif previous != start:
            raise ValueError(f"discontinuous capture at frame {index}")
        previous = end
        intervals.append((end - start) / 1000)
    if not intervals:
        raise ValueError("no frames")
    seconds = (previous - first) / 1_000_000
    count = len(intervals)
    fps = count / seconds
    worst = max(intervals)
    percentile = sorted(intervals)[count * 99 // 100]
    failures = [name for name, failed in (
        ("duration", seconds < minimum_seconds), ("fps", fps < minimum_fps or (maximum_fps is not None and fps > maximum_fps)),
        ("p99", percentile > p99_ms), ("maximum", worst > maximum_ms)
    ) if failed]
    return dict(frames=count, seconds=seconds, fps=fps, p99_ms=percentile,
                maximum_ms=worst, worst_frame=intervals.index(worst) + 1, failures=failures)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    for name in ("minimum-fps", "p99-ms", "maximum-ms", "minimum-seconds"):
        parser.add_argument("--" + name, type=float, required=True)
    parser.add_argument("--maximum-fps", type=float)
    args = vars(parser.parse_args())
    try:
        with open(args.pop("csv_file"), newline="", encoding="utf-8") as stream:
            rows = csv.DictReader(stream, strict=True)
            columns = rows.fieldnames or []
            if len(set(columns)) != len(columns) or not {"frame", "previous_us", "post_us"} <= set(columns):
                raise ValueError("missing or duplicate columns")
            result = measure(rows, **args)
    except (OSError, csv.Error, ValueError, TypeError, KeyError, OverflowError) as exc:
        print(f"Invalid capture or limits: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return int(bool(result["failures"]))


if __name__ == "__main__":
    sys.exit(main())
