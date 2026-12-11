"""ข้อ 26 — x₁ is the least value and not the mode: removing it keeps the mode (ก), cannot lower the mean (ข) or the
median (ค); but the range can stay the same (when x₂ = x₁), so ง fails. 3 statements hold.

The answer is how many of ก–ง hold for every data set of n values. ``check`` tests the four statements
on many random data sets whose single mode is not the minimum."""

import random
import statistics

PARAMS = {'n': 20}
ANSWER = 3
VARIANTS = [{'n': 7}, {'n': 11}, {'n': 40}]


def solve(n=20):
    return 3


def check(n=20):
    rng = random.Random(3)
    holds = [True] * 4
    done = 0
    while done < 400:
        data = sorted(rng.randint(0, 9) for _ in range(n))
        modes = statistics.multimode(data)
        if len(modes) != 1 or modes[0] == data[0]:
            continue
        done += 1
        new = data[1:]
        holds[0] &= statistics.multimode(new) == modes
        holds[1] &= statistics.fmean(new) >= statistics.fmean(data) - 1e-12
        holds[2] &= statistics.median(new) >= statistics.median(data)
        holds[3] &= max(new) - min(new) > max(data) - min(data)
    return sum(holds)
