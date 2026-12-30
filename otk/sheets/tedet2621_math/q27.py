"""ข้อ 27 — 55 − 36: the baskets 9 and 10.

``check`` shares the baskets out; m is the 15 of Mary."""
PARAMS = {'m': 15}
ANSWER = 19
VARIANTS = [{'m': 17}]


def solve(m=15):
    return sum(range(1, 11)) - 5 - 9 - 7 - m


def check(m=15):
    found = set()
    def share(left, wanted):
        if not wanted:
            found.add(sum(left))
            return
        for a in left:
            b = wanted[0] - a
            if a < b and b in left:
                share(left - {a, b}, wanted[1:])
    share(frozenset(range(1, 11)), (5, 9, 7, m))
    return found.pop() if len(found) == 1 else None

