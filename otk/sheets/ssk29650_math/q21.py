"""ข้อ 1.21 — two sauces and two oils cost 182, leaving 318 from 500 (statement 3); the others give 70.50, 39.25 and 13 in change.

The answer is the true statement. Prices are in satang. ``check`` uses floats."""

PARAMS = {'oil': 4750, 'fish': 2125, 'sauce': 1975, 'ketchup': 4350}
ANSWER = 3
VARIANTS = [{'fish': 2175}, {'oil': 4800}, {'sauce': 1650}]


def solve(oil=4750, fish=2125, sauce=1975, ketchup=4350):
    sts = [20000 - (2 * ketchup + 2 * fish) == 7150, 10000 - (2 * sauce + fish) == 3825, 50000 - (2 * oil + 2 * ketchup) == 31800,
           10000 - (2 * sauce + oil) == 2300]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(oil=4750, fish=2125, sauce=1975, ketchup=4350):
    c = lambda x, y: abs(x - y) < 1e-9
    o, f, s, k = (x / 100 for x in (oil, fish, sauce, ketchup))
    sts = [c(200 - 2 * k - 2 * f, 71.5), c(100 - 2 * s - f, 38.25), c(500 - 2 * o - 2 * k, 318), c(100 - 2 * s - o, 23)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
