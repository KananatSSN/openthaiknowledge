"""ข้อ 6 — weekdays only, distances 1, 1.5, 2, 2.5, 3, 2.5, 2, 1.5, then again (period 8). From Monday 1 March to Wednesday 31 March
2570 there are 23 running days; the 23rd is day 7 of the cycle: 2 km.

The answer is the distance in km. ``solve`` counts weekdays and uses the cycle; ``check`` walks the days one by one, turning at 3 and
1 km."""

PARAMS = {'day': 31, 'lo': 1.0, 'hi': 3.0, 'step': 0.5}
ANSWER = 2.0
VARIANTS = [{'day': 30}, {'day': 26}, {'hi': 4.0}]
NOTE = '1 March 2570 is a Monday, as the stem says.'


def solve(day=31, lo=1.0, hi=3.0, step=0.5):
    run_days = sum(1 for d in range(day) if d % 7 < 5)
    n = round((hi - lo) / step)
    cyc = [lo + step * i for i in range(n + 1)] + [hi - step * i for i in range(1, n)]
    return cyc[(run_days - 1) % len(cyc)] if (day - 1) % 7 < 5 else None


def check(day=31, lo=1.0, hi=3.0, step=0.5):
    dist, up, last = lo, True, None
    first = True
    for d in range(day):
        if d % 7 >= 5:
            last = None
            continue
        if not first:
            if up and dist >= hi:
                up = False
            elif not up and dist <= lo:
                up = True
            dist += step if up else -step
        first = False
        last = dist
    return last
