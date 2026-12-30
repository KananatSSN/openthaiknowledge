"""ข้อ 10 — One half and two quarters. The answer is the option number.

``check`` compares angles; o lists the parts in twenty-fourths."""
PARAMS = {'o': ((12, 12, 0), (12, 6, 6), (9, 6, 9), (8, 8, 8), (3, 3, 18))}
ANSWER = 2
VARIANTS = [{'o': ((12, 12, 0), (8, 8, 8), (9, 6, 9), (12, 6, 6), (3, 3, 18))}]


def solve(o=((12, 12, 0), (12, 6, 6), (9, 6, 9), (8, 8, 8), (3, 3, 18))):
    return o.index(tuple(24 * n // 8 for n in (4, 2, 2))) + 1


def check(o=((12, 12, 0), (12, 6, 6), (9, 6, 9), (8, 8, 8), (3, 3, 18))):
    fit = [k for k, t in enumerate(o, 1) if [360 * v // 24 for v in t] == [45 * n for n in (4, 2, 2)]]
    return fit[0] if len(fit) == 1 else None

