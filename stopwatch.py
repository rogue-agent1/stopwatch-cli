#!/usr/bin/env python3
"""Stopwatch and timer — terminal countdown and lap timer."""
import sys, time
def stopwatch():
    print("Stopwatch started. Press Ctrl+C for lap, Ctrl+C twice to stop.")
    start = time.time(); laps = []; last = start
    try:
        while True:
            elapsed = time.time() - start
            print(f"\r  {elapsed:.2f}s", end="", flush=True)
            time.sleep(0.05)
    except KeyboardInterrupt:
        total = time.time() - start
        print(f"\n  Total: {total:.2f}s")
def countdown(seconds):
    for i in range(seconds, 0, -1):
        m, s = divmod(i, 60)
        print(f"\r  {m:02d}:{s:02d}", end="", flush=True)
        time.sleep(1)
    print("\r  00:00 — Time's up!")
if __name__ == "__main__":
    if len(sys.argv) > 1:
        countdown(int(sys.argv[1]))
    else:
        stopwatch()
