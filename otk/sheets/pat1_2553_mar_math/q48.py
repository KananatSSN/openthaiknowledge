"""ข้อ 48 — 9 × 1089 = 9801, so b = 0.

9 is ``m``; other values can have no solution. ``check`` tests every four-digit number."""
PARAMS = {'m': 9}
ANSWER = 0
VARIANTS = [{'m': 4}, {'m': 2}, {'m': 3}]


def solve(m):
    out = set()
    for a in range(1, 10 // m + 1):                       # m·a has one digit
        for d in range(1, 10):
            if m * d % 10 != a:
                continue
            for b in range(10):
                # 1000d + 100c + 10b + a = m(1000a + 100b + 10c + d), solved for c
                top = m * (1000 * a + 100 * b + d) - 1000 * d - 10 * b - a
                c, rest = divmod(top, 100 - 10 * m)
                if not rest and 0 <= c <= 9 and len({a, b, c, d}) == 4:
                    out.add(b)
    return out.pop() if len(out) == 1 else None


def check(m):
    out = {int(str(n)[1]) for n in range(1000, 10000 // m + 1) if len(set(str(n))) == 4 and str(m * n) == str(n)[::-1]}
    return out.pop() if len(out) == 1 else None
