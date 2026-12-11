"""ข้อ 23 — bₙ = a₃ₙ₋₂ is arithmetic with difference 3d (ก); b₁ … b₁₁ average to b₆ = a₁₆ (ข); a₁ and a₃₁ average to a₁₆ (ค);
b₂ and b₁₀ average to b₆ = a₁₆ (ง). All 4.

The answer is how many of the statements hold for every arithmetic a. ``check`` tests random sequences."""

import random
from fractions import Fraction

PARAMS = {'statements': ('b_arith', 'b_mean_a16', 'a1_a31_a16', 'b2_b10_a16')}
ANSWER = 4
VARIANTS = [{'statements': ('b_arith', 'b1_b11_a17')}, {'statements': ('b2_b10_a16', 'b_mean_a15')},
            {'statements': ('a1_a31_a16',)}]


def _b(a, n):
    return a[3 * n - 3]                               # bₙ = a₃ₙ₋₂ (lists from index 0)


TRUTH = {'b_arith': True, 'b_mean_a16': True, 'a1_a31_a16': True, 'b2_b10_a16': True,
         'b1_b11_a17': False, 'b_mean_a15': False}


def solve(statements=PARAMS['statements']):
    return sum(TRUTH[s] for s in statements)


def check(statements=PARAMS['statements']):
    rng = random.Random(23)
    tests = {
        'b_arith': lambda a: len({_b(a, n + 1) - _b(a, n) for n in range(1, 11)}) == 1,
        'b_mean_a16': lambda a: Fraction(sum(_b(a, n) for n in range(1, 12)), 11) == a[15],
        'a1_a31_a16': lambda a: Fraction(a[0] + a[30], 2) == a[15],
        'b2_b10_a16': lambda a: Fraction(_b(a, 2) + _b(a, 10), 2) == a[15],
        'b1_b11_a17': lambda a: Fraction(_b(a, 1) + _b(a, 11), 2) == a[16],
        'b_mean_a15': lambda a: Fraction(sum(_b(a, n) for n in range(1, 12)), 11) == a[14],
    }
    seqs = []
    for _ in range(30):
        a1, d = rng.randint(-20, 20), rng.choice([x for x in range(-9, 10) if x])
        seqs.append([a1 + i * d for i in range(31)])
    return sum(all(tests[s](a) for a in seqs) for s in statements)
