import time, sys, argparse

def main():
    p = argparse.ArgumentParser(description="Stopwatch with laps")
    p.add_argument("--laps", type=int, default=0, help="Auto-lap every N seconds")
    args = p.parse_args()
    print("Stopwatch started (Ctrl+C to stop)")
    start = time.time()
    lap_start = start
    lap_n = 0
    try:
        while True:
            elapsed = time.time() - start
            m, s = divmod(elapsed, 60)
            h, m = divmod(m, 60)
            sys.stdout.write(f"\r  {int(h):02d}:{int(m):02d}:{s:05.2f}")
            sys.stdout.flush()
            if args.laps > 0 and elapsed - (lap_start - start) >= args.laps:
                lap_n += 1
                lap_time = time.time() - lap_start
                sys.stdout.write(f"  [Lap {lap_n}: {lap_time:.2f}s]\n")
                lap_start = time.time()
            time.sleep(0.05)
    except KeyboardInterrupt:
        total = time.time() - start
        print(f"\nTotal: {total:.2f}s")

if __name__ == "__main__":
    main()
