"""ข้อ 17 — 32 and 30 students; the means are 245 and 244.5; both medians and the mode are 245. The answer is the option number.

``check`` lists the shoe sizes; g lists the numbers of class 1."""
from statistics import mean, median, mode

PARAMS = {'g': (1, 4, 8, 8, 5, 4, 2)}
ANSWER = 4
VARIANTS = [{'g': (1, 3, 5, 7, 7, 5, 2)}]


def solve(g=(1, 4, 8, 8, 5, 4, 2)):
    h = (2, 3, 6, 9, 6, 3, 1)
    def middle(c):                               # twice the median position in steps of 5 mm
        cum = [sum(c[:i + 1]) for i in range(7)]
        n = cum[-1]
        return sum(next(i for i in range(7) if cum[i] >= p) for p in ((n + 1) // 2, n // 2 + 1))
    a = sum(g) == sum(h)
    b = sum(i * x for i, x in enumerate(g)) * sum(h) > sum(i * x for i, x in enumerate(h)) * sum(g)
    c = middle(g) > 2 * h.index(max(h))
    d = middle(g) == middle(h)
    return {(1, 0, 0, 0): 1, (0, 1, 0, 0): 2, (1, 0, 1, 0): 3, (0, 1, 0, 1): 4, (0, 1, 1, 1): 5, (1, 1, 0, 1): None}.get((a, b, c, d))


def check(g=(1, 4, 8, 8, 5, 4, 2)):
    sizes = range(230, 261, 5)
    one = [s for s, n in zip(sizes, g) for _ in range(n)]
    two = [s for s, n in zip(sizes, (2, 3, 6, 9, 6, 3, 1)) for _ in range(n)]
    true = ''
    if len(one) == len(two):
        true += 'a'
    if mean(one) > mean(two):
        true += 'b'
    if median(one) > mode(two):
        true += 'c'
    if median(one) == median(two):
        true += 'd'
    return {'a': 1, 'b': 2, 'ac': 3, 'bd': 4, 'bcd': 5}.get(true)

