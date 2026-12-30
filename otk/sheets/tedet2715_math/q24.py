"""ข้อ 24 — At the second station 4 · 2 + 3 · 3 + 1 · 7.

``check`` moves the goods from station to station; w lists the masses."""
PARAMS = {'w': (4, 2, 3, 1)}
ANSWER = 24
VARIANTS = [{'w': (4, 2, 3, 5)}]


def solve(w=(4, 2, 3, 1)):
    p = (0, 2, 5, 9)
    return min(sum(m * abs(x - y) for m, x in zip(w, p)) for y in p)


def check(w=(4, 2, 3, 1)):
    way = (2, 3, 4)
    return sum(d * min(sum(w[:i + 1]), sum(w[i + 1:])) for i, d in enumerate(way))      # over each track goes the lighter side

