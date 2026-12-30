"""ข้อ 5 — 20/160. The answer is the option number.

``check`` compares with every option; o lists the options in thousandths."""
PARAMS = {'o': (12.5, 14, 35, 70, 125)}
ANSWER = 5
VARIANTS = [{'o': (125, 14, 35, 70, 12.5)}]


def solve(o=(12.5, 14, 35, 70, 125)):
    return o.index(1000 * 20 / (20 + 140)) + 1


def check(o=(12.5, 14, 35, 70, 125)):
    ok = [k for k, v in enumerate(o, 1) if v * 160 == 20 * 1000]
    return ok[0] if len(ok) == 1 else None

