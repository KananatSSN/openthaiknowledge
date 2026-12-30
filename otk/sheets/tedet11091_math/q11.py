"""ข้อ 11 — 30 · 10⁹. The answer is the option number.

``check`` climbs the table."""
PARAMS = {'o': [3000000000, 30000000000, 300000000000, 3000000000000, 30000000000000]}
ANSWER = 2
VARIANTS = [{'o': [30000000000, 300000000000, 3000000000000, 30000000000000, 3000000000]}]


def solve(o=[3000000000, 30000000000, 300000000000, 3000000000000, 30000000000000]):
    return o.index(30 * 10 ** 12 // 10 ** 3) + 1


def check(o=[3000000000, 30000000000, 300000000000, 3000000000000, 30000000000000]):
    n = 30
    for _ in ('giga to tera', 'mega to giga', 'kilo to mega'):
        n *= 1000
    return next(k for k, x in enumerate(o, 1) if x == n)

