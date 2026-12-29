"""ข้อ 17 — Adding one more copy of the mode keeps it the only mode; tied middle values keep the median, and adding the mean keeps the mean.

n is the number of data. The answer lists the statements that always hold: ``solve`` tests ข and ค on one
witness each, ``check`` looks for counterexamples in random data with a single mode."""
import random
from collections import Counter
from fractions import Fraction
from statistics import median

PARAMS = {'n': 21}
ANSWER = 'ก'
VARIANTS = [{'n': 9}, {'n': 15}, {'n': 31}]


def solve(n=21):
    witness = [0] + [1] * (n - 1)                # one mode; its middle values are tied
    median_rises = median(witness[1:]) > median(witness)
    m = Fraction(sum(witness), n)
    mean_rises = (sum(witness) + 2 * m) / (n + 2) > m
    # ก: the mode's count rises by 1 (or is restored), no other count rises.
    return ', '.join(k for k, t in (('ก', True), ('ข', median_rises), ('ค', mean_rises)) if t)


def check(n=21):
    rng, ok = random.Random(n), {'ก': True, 'ข': True, 'ค': True}

    def modes(xs):
        c = Counter(xs)
        return [v for v, k in c.items() if k == max(c.values())]

    tried = 0
    while tried < 1500:
        xs = sorted(rng.randint(1, 6) for _ in range(n))
        if len(modes(xs)) != 1:
            continue
        tried += 1
        mode, mean = modes(xs)[0], Fraction(sum(xs), n)
        ok['ก'] &= modes(xs[1:] + [mode]) == [mode]
        ok['ข'] &= median(xs[1:]) > median(xs)
        ok['ค'] &= (sum(xs) + 2 * mean) / (n + 2) > mean
    return ', '.join(k for k, t in ok.items() if t)
