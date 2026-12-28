#!/usr/bin/env python3
"""Check timed windows of 16-bit PCM WAV. Exit 1 for mismatches, 2 for bad inputs."""
import argparse
import array
import json
import math
import sys
import wave


def db(value):
    return 20 * math.log10(max(value / 32768, 1e-6))


def measure(wav, start, end):
    rate, count = wav.getframerate(), wav.getnchannels()
    first, last = round(start * rate), round(end * rate)
    if not 0 <= first < last <= wav.getnframes():
        raise ValueError("window outside recording or empty")
    wav.setpos(first)
    sums = [0] * count
    peak = 0
    left = last - first
    while left:
        size = min(left, 8192)
        data = array.array("h", wav.readframes(size))
        if len(data) != size * count:
            raise ValueError("truncated audio")
        if sys.byteorder != "little":
            data.byteswap()
        peak = max(peak, max(data), -min(data))
        for i in range(count):
            sums[i] += sum(x * x for x in data[i::count])
        left -= size
    return db(peak), [db(math.sqrt(v / (last - first))) for v in sums]


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog=(
        "Example: check_mix.py output.wav --quiet 2 3 -75 --audible 5 6 -45. "
        "Quiet bounds the sample peak. Audible requires RMS in at least one channel. "
        "Times in seconds, thresholds in dBFS, measurement floor -120 dBFS."))
    parser.add_argument("wav")
    for kind in ("quiet", "audible"):
        parser.add_argument("--" + kind, type=float, nargs=3, action="append",
                            metavar=("START", "END", "DBFS"), default=[])
    args = parser.parse_args()
    results = []
    try:
        with wave.open(args.wav, "rb") as wav:
            if wav.getsampwidth() != 2 or wav.getcomptype() != "NONE":
                raise ValueError("expected 16-bit PCM")
            for kind in ("quiet", "audible"):
                for start, end, limit in getattr(args, kind):
                    if not -120 < limit <= 0 or not 0 <= start < end <= wav.getnframes()/wav.getframerate():
                        raise ValueError("invalid time range or threshold")
                    peak, rms = measure(wav, start, end)
                    ok = peak <= limit if kind == "quiet" else max(rms) >= limit
                    results.append(dict(kind=kind, start=start, end=end, limit=limit,
                                        peak=round(peak, 2), rms=[round(v, 2) for v in rms], passed=ok))
    except (OSError, EOFError, wave.Error, ValueError) as exc:
        parser.error(str(exc))
    if not results:
        parser.error("specify at least one --quiet or --audible window")
    print(json.dumps(results, indent=2))
    return int(any(not r["passed"] for r in results))


if __name__ == "__main__":
    sys.exit(main())
