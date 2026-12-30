"""ข้อ 3 — A square is never negative, and every k ≥ 0 has a root. The answer is the option number.

``check`` tests values of k; order lists the options."""
PARAMS = {'order': ('<', '<=', '=', '>', '>=')}
ANSWER = 5
VARIANTS = [{'order': ('>=', '<=', '=', '>', '<')}]


def solve(order=('<', '<=', '=', '>', '>=')):
    return order.index('>=') + 1


def check(order=('<', '<=', '=', '>', '>=')):
    test = {'<': lambda k: k < 0, '<=': lambda k: k <= 0, '=': lambda k: k == 0, '>': lambda k: k > 0, '>=': lambda k: k >= 0}
    solvable = {k * k for k in range(8)}             # (x - 3)^2 over the integers from 3 to 10
    ok = [i for i, s in enumerate(order, 1) if all(test[s](k) == (k in solvable) for k in (-9, -4, -1, 0, 1, 4, 9))]
    return ok[0] if len(ok) == 1 else None

