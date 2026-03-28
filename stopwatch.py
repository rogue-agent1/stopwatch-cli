#!/usr/bin/env python3
"""Stopwatch — start, lap, stop with timing."""
import sys, time
def fmt(t):
    m, s = divmod(t, 60); h, m = divmod(int(m), 60)
    return f"{h}:{m:02d}:{s:06.3f}" if h else f"{m}:{s:06.3f}"
def cli():
    print("  Stopwatch — press Enter for lap, Ctrl+C to stop")
    start = time.time(); laps = []; lap_start = start
    try:
        while True:
            input(); now = time.time()
            lap_time = now - lap_start; total = now - start
            laps.append(lap_time); lap_start = now
            print(f"  Lap {len(laps):>2}: {fmt(lap_time)}  (total: {fmt(total)})")
    except (KeyboardInterrupt, EOFError):
        total = time.time() - start
        print(f"\n  Total: {fmt(total)}  Laps: {len(laps)}")
        if laps: print(f"  Avg lap: {fmt(sum(laps)/len(laps))}  Best: {fmt(min(laps))}  Worst: {fmt(max(laps))}")
if __name__ == "__main__": cli()
