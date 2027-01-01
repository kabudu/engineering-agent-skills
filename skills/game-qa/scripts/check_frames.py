"""Check a continuous sequence of measured wall-clock frame intervals."""
import argparse
import csv
import json
import math
import sys


def measure(rows, minimum_fps, p99_ms, maximum_ms, minimum_seconds, maximum_fps=None, group_by=(), require=(),
            short_ms=None, maximum_short_run=None):
    limits = minimum_fps, p99_ms, maximum_ms, minimum_seconds
    if not all(math.isfinite(x) and x > 0 for x in limits) or maximum_ms < p99_ms:
        raise ValueError("invalid timing limits")
    if maximum_fps is not None and (not math.isfinite(maximum_fps) or maximum_fps < minimum_fps):
        raise ValueError("invalid frame rate range")
    if len(set(group_by)) != len(group_by):
        raise ValueError("duplicate grouping field")
    expected = dict(require)
    if len(expected) != len(require) or any(not k.strip() or not v.strip() for k, v in expected.items()):
        raise ValueError("invalid or duplicate required field")
    if short_ms is not None or maximum_short_run is not None:
        if (short_ms is None or not math.isfinite(short_ms) or not 0 < short_ms < p99_ms
                or type(maximum_short_run) is not int or maximum_short_run < 0):
            raise ValueError("supply a positive short interval below the p99 limit and a nonnegative run limit")
    run = longest = total_short = 0
    first_longest = None
    violations = {}
    groups = {}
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
        dt = (end - start) / 1000
        intervals.append(dt)
        if short_ms is not None:
            run = run + 1 if dt < short_ms else 0
            total_short += int(dt < short_ms)
            if run > longest:
                longest, first_longest = run, index - run + 1
        for field, value in expected.items():
            observed = row.get(field)
            if observed is None or not str(observed).strip():
                raise ValueError(f"missing {field} at frame {index}")
            if str(observed) != value:
                violations.setdefault(field, dict(count=0, first_frame=index))["count"] += 1
        if group_by:
            key = tuple(row.get(name) for name in group_by)
            if any(value is None or not str(value).strip() for value in key):
                raise ValueError(f"missing group at frame {index}")
            group = groups.setdefault(key, dict(labels=dict(zip(group_by, key)), frames=0,
                                                above_p99_limit=0, maximum_ms=0, worst_frame=None))
            group["frames"] += 1
            group["above_p99_limit"] += int(dt > p99_ms)
            if dt > group["maximum_ms"]:
                group.update(maximum_ms=dt, worst_frame=index)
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
    failures.extend(violations)
    result = dict(frames=count, seconds=seconds, fps=fps, p99_ms=percentile,
                maximum_ms=worst, worst_frame=intervals.index(worst) + 1, failures=failures)
    if short_ms is not None:
        result["short_intervals"] = dict(below_ms=short_ms, count=total_short, longest_run=longest,
                                         first_frame=first_longest)
        if longest > maximum_short_run:
            failures.append("short_run")
    if group_by:
        result["groups"] = list(groups.values())
    if expected:
        result["violations"] = violations
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    for name in ("minimum-fps", "p99-ms", "maximum-ms", "minimum-seconds"):
        parser.add_argument("--" + name, type=float, required=True)
    parser.add_argument("--maximum-fps", type=float)
    parser.add_argument("--short-ms", type=float, help="Count consecutive intervals strictly below this duration.")
    parser.add_argument("--maximum-short-run", type=int, help="Longest permitted run. Supply with --short-ms.")
    parser.add_argument("--group-by", action="append", default=[], metavar="COLUMN",
                        help="Report counts and peaks by label. Repeat to combine columns.")
    parser.add_argument("--require", nargs=2, action="append", default=[], metavar=("COLUMN", "VALUE"),
                        help="Require a literal value on every frame. Repeat for different columns.")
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
