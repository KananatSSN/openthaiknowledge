"""ข้อ 2 — 50 · 20 · 4. The answer is the option number.

``check`` compares the two volumes."""
PARAMS = {'o': [1000, 2000, 3000, 4000, 5000]}
ANSWER = 4
VARIANTS = [{'o': [2000, 3000, 4000, 5000, 1000]}]


def solve(o=[1000, 2000, 3000, 4000, 5000]):
    return o.index(50 * 20 * (34 - 30)) + 1


def check(o=[1000, 2000, 3000, 4000, 5000]):
    return next(k for k, v in enumerate(o, 1) if 50 * 20 * 30 + v == 50 * 20 * 34)

