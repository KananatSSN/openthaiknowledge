"""ข้อ 26 — 25, 30 and 20 people do not like one of the three, so at most 75 miss something: at least 25 like all three.

``n`` = 100 and ``likes`` = (75, 70, 80); everyone likes at least one. ``check`` tries the sizes with the smallest pairs."""
PARAMS = {'n': 100, 'likes': (75, 70, 80)}
ANSWER = 25
VARIANTS = [{'likes': (90, 80, 70)}, {'n': 20, 'likes': (15, 14, 16)}, {'n': 50, 'likes': (20, 25, 30)}]


def solve(n, likes):
    return max(0, sum(likes) - 2 * n)


def check(n, likes):
    # all three x; people who miss exactly one or two of them must cover the rest
    a, b, c = likes
    for x in range(min(likes) + 1):
        for ab in range(min(a, b) - x + 1):
            for ac in range(min(a - ab, c) - x + 1):
                # a only is fixed; find bc from the total n
                bc = a + b + c - ab - ac - 2 * x - n
                if bc >= 0 and b - ab - bc - x >= 0 and c - ac - bc - x >= 0 and a - ab - ac - x >= 0:
                    return x
    return None
