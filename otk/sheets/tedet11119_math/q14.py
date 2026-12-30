"""ข้อ 14 — Half of 4,800 ml. The answer is the option number.

``check`` pours each amount; o lists the amounts in millilitres."""
PARAMS = {'o': [1200, 1400, 2200, 2400, 4800]}
ANSWER = 4
VARIANTS = [{'o': [1400, 2200, 2400, 4800, 1200]}]


def solve(o=[1200, 1400, 2200, 2400, 4800]):
    return o.index((16900 - 12100) // 2) + 1


def check(o=[1200, 1400, 2200, 2400, 4800]):
    return next(k for k, x in enumerate(o, 1) if 16900 - x == 12100 + x)

