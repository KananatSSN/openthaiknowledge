"""ข้อ 27 — the ten known values sum to 52; range = median = mean forces {a, b} = {3, 5}: the data
3, 3, 3, 4, 4, 5, 5, 5, 6, 7, 7, 8 have range, median and mean 5, so ab = 15.

The answer is ab (None unless one product fits). ``solve`` fixes the mean m = (52 + a + b)/12 first and
needs the range to equal it; ``check`` tries every pair and computes all three statistics."""

from fractions import Fraction

PARAMS = {'known': (4, 4, 3, 3, 6, 5, 5, 8, 7, 7)}
ANSWER = 15
VARIANTS = [{'known': (9, 4, 5, 5, 10, 5, 8, 3, 9, 6)}, {'known': (6, 5, 7, 9, 5, 3, 8, 5, 8, 3)},
            {'known': (5, 7, 5, 9, 5, 7, 5, 7, 6, 8)}]


def solve(known=(4, 4, 3, 3, 6, 5, 5, 8, 7, 7)):
    n, s = len(known) + 2, sum(known)
    products = set()
    for total in range(2, 200):                           # a + b
        m = Fraction(s + total, n)
        for a in range(1, total):
            b = total - a
            data = sorted(known + (a, b))
            if data[-1] - data[0] == m and Fraction(data[n // 2 - 1] + data[n // 2], 2) == m:
                products.add(a * b)
    return products.pop() if len(products) == 1 else None


def check(known=(4, 4, 3, 3, 6, 5, 5, 8, 7, 7)):
    products = set()
    for a in range(1, 100):
        for b in range(1, 100):
            data = list(known) + [a, b]
            n = len(data)
            mean = Fraction(sum(data), n)
            lower = [x for x in data if sum(y < x for y in data) < n // 2]
            mid1 = max(lower)
            mid2 = min(x for x in data if sum(y <= x for y in data) > n // 2)
            if max(data) - min(data) == mean == Fraction(mid1 + mid2, 2):
                products.add(a * b)
    return products.pop() if len(products) == 1 else None
