#!/usr/bin/env python3
"""stopwatch - CLI stopwatch with lap support."""
import sys, time
def run():
    print("Stopwatch - Press Enter for lap, Ctrl+C to stop")
    start=time.time(); laps=[]; lap_start=start
    try:
        while True:
            input()
            now=time.time(); elapsed=now-start; lap_time=now-lap_start
            laps.append(lap_time); lap_start=now
            print(f"  Lap {len(laps):3d}: {lap_time:.3f}s  (Total: {elapsed:.3f}s)")
    except KeyboardInterrupt:
        total=time.time()-start
        print(f"\n{'='*40}")
        print(f"Total time: {total:.3f}s")
        if laps:
            print(f"Laps: {len(laps)}")
            print(f"Fastest: {min(laps):.3f}s")
            print(f"Slowest: {max(laps):.3f}s")
            print(f"Average: {sum(laps)/len(laps):.3f}s")
if __name__=="__main__":
    if "--demo" in sys.argv:
        start=time.time()
        for i in range(5):
            time.sleep(0.1*(i+1)); elapsed=time.time()-start
            print(f"  Lap {i+1}: {0.1*(i+1):.1f}s (Total: {elapsed:.3f}s)")
        print(f"Total: {time.time()-start:.3f}s")
    else: run()
