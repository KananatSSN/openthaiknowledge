"""ข้อ 4 — Between 6,532 and 6,579. The answer is the option number.

``check`` sorts all four cards; o lists the cards."""
PARAMS = {'o': (6467, 6509, 6527, 6560, 6581)}
ANSWER = 4
VARIANTS = [{'o': (6467, 6509, 6560, 6527, 6581)}]


def solve(o=(6467, 6509, 6527, 6560, 6581)):
    return [6532 < v < 6579 for v in o].index(True) + 1


def check(o=(6467, 6509, 6527, 6560, 6581)):
    fit = [k for k, v in enumerate(o, 1) if sorted([6579, v, 6532, 6436]).index(v) == 2]
    return fit[0] if len(fit) == 1 else None

