#!/usr/bin/env python3
"""stopwatch - Stopwatch with laps."""
import sys,argparse,json,time
def main():
    p=argparse.ArgumentParser(description="Stopwatch")
    p.add_argument("--laps",type=int,default=0,help="Auto-lap every N seconds")
    p.add_argument("--duration",type=int,default=10,help="Run for N seconds")
    p.add_argument("--json",action="store_true")
    args=p.parse_args()
    start=time.time();laps=[];last_lap=start
    while time.time()-start<args.duration:
        elapsed=time.time()-start
        if args.laps and elapsed-last_lap+start>=args.laps:
            laps.append(round(elapsed,3));last_lap=time.time()
        time.sleep(0.01)
    total=round(time.time()-start,3)
    if args.json:print(json.dumps({"total_seconds":total,"laps":laps,"lap_count":len(laps)}))
    else:print(f"Total: {total}s, Laps: {len(laps)}")
if __name__=="__main__":main()
