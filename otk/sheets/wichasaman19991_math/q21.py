"""ข้อ 21 — Ranges 8 < 10; median 38 > Q₁ 36; Q₃ 39 is below the later median 40 ≤ P₆₀, so only ข holds.

Each tuple is (min, Q₁, median, Q₃, max) read from the box plots. ``solve`` bounds P₆₀ between the
median and Q₃; ``check`` builds 15 weights with those quartiles and computes P₆₀."""
import random

PARAMS = {'before': (33, 37, 38, 39, 41), 'after': (35, 36, 40, 42, 45)}
ANSWER = 'ข'
VARIANTS = [{'before': (33, 37, 38, 43, 44)}, {'before': (30, 37, 38, 39, 41)}, {'before': (33, 34, 35, 39, 41)}]


def solve(before=(33, 37, 38, 39, 41), after=(35, 36, 40, 42, 45)):
    assert before[3] <= after[2] or before[3] > after[3]         # else the plots cannot decide ค
    truth = {'ก': before[4] - before[0] > after[4] - after[0], 'ข': before[2] > after[1],
             'ค': before[3] > after[3]}
    return ', '.join(k for k, t in truth.items() if t)


def check(before=(33, 37, 38, 39, 41), after=(35, 36, 40, 42, 45)):
    rng, seen = random.Random(21), set()

    def sample(five):                            # n = 15: quartiles are the 4th, 8th and 12th values
        xs = [five[0]]
        for lo, hi, k in zip(five, five[1:], (2, 3, 3, 2)):
            xs += sorted(rng.uniform(lo, hi) for _ in range(k)) + [hi]
        return xs

    for _ in range(200):
        b, a = sample(before), sample(after)
        assert len(a) == len(b) == 15
        p60 = a[8] + 0.6 * (a[9] - a[8])         # position 0.6 · 16 = 9.6
        truth = {'ก': b[-1] - b[0] > a[-1] - a[0], 'ข': b[7] > a[3], 'ค': b[11] > p60}
        seen.add(', '.join(k for k, t in truth.items() if t))
    assert len(seen) == 1
    return seen.pop()
