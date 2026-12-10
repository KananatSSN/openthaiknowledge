"""ข้อ 25 — adding the mode raises its count (ก); adding the median puts it in the middle of the 101 values (ข);
adding the mean keeps the total-over-count ratio (ค); a, m and x̄ lie between the smallest and largest
values, so the range does not change (ง). All four hold.

The answer is how many of ก–ง hold for a data set of n values with a single mode. ``solve`` applies those
arguments; ``check`` tests the four statements on many random data sets."""

import random
import statistics

PARAMS = {'n': 100}
ANSWER = 4
VARIANTS = [{'n': 7}, {'n': 51}, {'n': 2}]


def solve(n=100):
    return 4 if n >= 2 else None


def check(n=100):
    rng = random.Random(11)
    holds = [True] * 4
    done = 0
    while done < 300:
        data = [rng.randint(0, 12) for _ in range(n)]
        modes = statistics.multimode(data)
        if len(modes) != 1:
            continue
        done += 1
        a, m, xbar = modes[0], statistics.median(data), statistics.fmean(data)
        holds[0] &= statistics.multimode(data + [a]) == [a]
        holds[1] &= statistics.median(data + [m]) == m
        holds[2] &= abs(statistics.fmean(data + [xbar]) - xbar) < 1e-9
        new = data + [a, m, xbar]
        holds[3] &= max(new) - min(new) == max(data) - min(data)
    return sum(holds)
