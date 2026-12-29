"""ข้อ 10 — a³ + 2a² − 5a − 6 = (a + 1)(a + 3)(a − 2).

``check`` divides by x − a for whole numbers a."""
PARAMS = {'r': 4}
ANSWER = -2
VARIANTS = [{'r': -4}, {'r': -12}]


def solve(r=4):
    k = abs(-2 - r)
    return sum(a for d in range(1, k + 1) if k % d == 0 for a in (d, -d) if a ** 3 + 2 * a * a - 5 * a - 2 == r)


def check(r=4):
    out = 0
    for a in range(-50, 51):
        v = 0
        for c in (1, 2, -5, -2):
            v = v * a + c
        out += a * (v == r)
    return out
