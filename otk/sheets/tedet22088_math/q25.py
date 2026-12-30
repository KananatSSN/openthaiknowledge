"""ข้อ 25 — The number of matches grows by 2x + 4.

``check`` lays the matches; d is the difference."""
PARAMS = {'d': 128}
ANSWER = 62
VARIANTS = [{'d': 28}]


def solve(d=128):
    return (d - 4) // 2


def check(d=128):
    def matches(n):
        sides = set()
        for r in range(n):
            for c in range(n - r):
                sides |= {('h', r, c), ('h', r + 1, c), ('v', r, c), ('v', r, c + 1)}
        return len(sides)


    return next(x for x in range(1, 200) if matches(x + 1) - matches(x) == d)

