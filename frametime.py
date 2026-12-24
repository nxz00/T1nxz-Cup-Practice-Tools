"""Read one positive frame duration in milliseconds per line from stdin.

Example: printf '4\n6\n10\n20\n' | python3 frametime.py
Reports rendering frame times, not network or input latency.
"""
import math
import sys


def summarize(lines):
    times = []
    for number, line in enumerate(lines, 1):
        try:
            value = float(line)
            if not math.isfinite(value) or value <= 0:
                raise ValueError
        except ValueError:
            raise ValueError(f"Line {number}: expected positive finite milliseconds") from None
        times.append(value)
    if not times:
        raise ValueError("No samples")
    times.sort()
    result = {"frames": len(times)}
    for p in (50, 95, 99):
        result[f"p{p}_ms"] = times[math.ceil(p * len(times) / 100) - 1]
    result["over_60fps_budget"] = sum(t > 1000 / 60 for t in times)
    return result


if __name__ == "__main__":
    try:
        for key, value in summarize(sys.stdin).items():
            print(key, value)
    except ValueError as error:
        sys.exit(str(error))
