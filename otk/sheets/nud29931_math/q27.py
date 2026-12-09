"""ข้อ 27 — which event is certain? (1) a coin's tails: 1/2; (2) 4 red pens drawn from 4 red, 2 pink, 2 blue: not certain; (3) 2 yellow from
1 yellow, 2 white: impossible; (4) 9 sweets from 7 grape, 3 apple, 3 orange always include at least 3 grape: certain (option 4).

The answer is the option whose probability is 1. ``solve`` uses the pigeonhole count and binomial probabilities; ``check`` lists draws.
"""

from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {"grape": 7, "others": 6, "take": 9, "least": 3}
ANSWER = 4
VARIANTS = [{"take": 8}, {"least": 4}, {"grape": 9, "least": 5}]


def _p_pens():
    return Fraction(comb(4, 4), comb(8, 4))


def solve(grape=7, others=6, take=9, least=3):
    probs = {1: Fraction(1, 2), 2: _p_pens(), 3: Fraction(0)}
    worst = take - min(others, take)              # grape drawn when every other sweet is taken first
    probs[4] = Fraction(1) if worst >= least else Fraction(sum(comb(grape, g) * comb(others, take - g)
                                                               for g in range(least, min(grape, take) + 1)), comb(grape + others, take))
    hits = [k for k, p in probs.items() if p == 1]
    return hits[0] if len(hits) == 1 else None


def check(grape=7, others=6, take=9, least=3):
    box = ["g"] * grape + ["o"] * others
    draws = list(combinations(range(len(box)), take))
    p4 = Fraction(sum(1 for d in draws if sum(box[i] == "g" for i in d) >= least), len(draws))
    pens = ["r"] * 4 + ["x"] * 4
    p2 = Fraction(sum(1 for d in combinations(range(8), 4) if all(pens[i] == "r" for i in d)), comb(8, 4))
    probs = {1: Fraction(1, 2), 2: p2, 3: Fraction(0), 4: p4}
    hits = [k for k, p in probs.items() if p == 1]
    return hits[0] if len(hits) == 1 else None
