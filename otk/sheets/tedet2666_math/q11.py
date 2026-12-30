"""ข้อ 11 — Days, hours, minutes. The answer is the option number.

``check`` computes all options; o lists number of days and the parts of a day."""
PARAMS = {'o': ((1080, 1440), (3, 86400), (3, 1440), (90, 1440), (90, 86400))}
ANSWER = 3
VARIANTS = [{'o': ((1080, 1440), (3, 1440), (3, 86400), (90, 1440), (90, 86400))}]


def solve(o=((1080, 1440), (3, 86400), (3, 1440), (90, 1440), (90, 86400))):
    return o.index((3, 24 * 60)) + 1


def check(o=((1080, 1440), (3, 86400), (3, 1440), (90, 1440), (90, 86400))):
    fit = [k for k, (a, b) in enumerate(o, 1) if a * b == 3 * 24 * 60]
    return fit[0] if len(fit) == 1 else None

