#!/usr/bin/env python3
"""stopwatch - Terminal stopwatch with lap times. Zero deps."""
import sys,time
def main():
    print('Stopwatch — Enter=lap, Ctrl+C=stop')
    start=time.time();laps=[];lap_start=start
    try:
        while True:
            input();now=time.time();lap=now-lap_start;total=now-start
            laps.append(lap);lap_start=now
            print(f'  Lap {len(laps)}: {lap:.3f}s  (total: {total:.3f}s)')
    except (KeyboardInterrupt,EOFError):
        total=time.time()-start
        print(f'\nTotal: {total:.3f}s  Laps: {len(laps)}')
        if laps:print(f'Best: {min(laps):.3f}s  Worst: {max(laps):.3f}s  Avg: {sum(laps)/len(laps):.3f}s')
if __name__=='__main__':main()
