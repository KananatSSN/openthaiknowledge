"""ข้อ 9 — sums of three draws from 1, 3, 9, 27, 81, 243 are base-3 numbers with digit total 3; distinct multisets give distinct sums,
so A has C(6 + 2, 3) = 56 members.

The answer is |A| for the powers b⁰, …, b⁵ and three draws. ``solve`` counts multisets; ``check`` collects the sums of ordered
draws."""

PARAMS = {'b': 3, 'k': 6, 'draws': 3}
ANSWER = 56
VARIANTS = [{'b': 2}, {'k': 4}, {'b': 10, 'draws': 4}]
NOTE = 'With b = 2 some sums coincide (1 + 1 = 2), which the variants exercise.'


def solve(b=3, k=6, draws=3):
    from itertools import combinations_with_replacement
    vals = [b ** i for i in range(k)]
    return len({sum(c) for c in combinations_with_replacement(vals, draws)})


def check(b=3, k=6, draws=3):
    from itertools import product
    vals = [b ** i for i in range(k)]
    return len({sum(c) for c in product(vals, repeat=draws)})
