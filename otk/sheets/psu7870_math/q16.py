"""ข้อ 16 — with the top and four sides painted, (n − 2)²(n − 1) cubes stay bare: 10² · 11 = 1100 at n = 12.

The answer is n. ``check`` counts unpainted unit cubes by coordinates."""

PARAMS = {'bare': 1100}
ANSWER = 12
VARIANTS = [{'bare': 392}, {'bare': 36}, {'bare': 2366}]


def solve(bare=1100):
    return next((n for n in range(2, 200) if (n - 2) ** 2 * (n - 1) == bare), None)


def check(bare=1100):
    for n in range(2, 30):
        c = sum(1 for x in range(n) for y in range(n) for z in range(n)
                if 0 < x < n - 1 and 0 < y < n - 1 and z < n - 1)
        if c == bare:
            return n
    return None
