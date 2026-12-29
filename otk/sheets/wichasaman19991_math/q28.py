"""ข้อ 28 — r⁷ = 128 gives r = 2 and a₁ = 25; the three-digit terms are 100, 200, 400 and 800.

Terms i and j are given (j − i odd, so r is unique). ``check`` lists the terms."""
import math

PARAMS = {'i': 3, 'ti': 100, 'j': 10, 'tj': 12_800}
ANSWER = 4
VARIANTS = [{'ti': 20, 'tj': 2560}, {'i': 2, 'ti': 6, 'j': 5, 'tj': 162}, {'ti': 7, 'tj': 896}]


def solve(i=3, ti=100, j=10, tj=12_800):
    r = round((tj / ti) ** (1 / (j - i)))
    first = max(1, i + math.ceil(math.log(100 / ti, r) - 1e-9))
    last = i + math.floor(math.log(999 / ti, r))
    return last - first + 1


def check(i=3, ti=100, j=10, tj=12_800):
    r = next(r for r in range(2, 100) if ti * r ** (j - i) == tj)
    terms = [ti * r ** k / r ** (i - 1) for k in range(40)]
    return sum(100 <= t <= 999 and t == int(t) for t in terms)
