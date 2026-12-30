"""ข้อ 23 — The line meets Y at −c/b < 0. The answer is the option number.

``check`` tests the claims on many lines with this graph; o is the order of the printed options."""
PARAMS = {'o': (0, 1, 2, 3, 4)}
ANSWER = 2
VARIANTS = [{'o': (0, 4, 2, 3, 1)}]


def solve(o=(0, 1, 2, 3, 4)):
    return o.index(1) + 1


def check(o=(0, 1, 2, 3, 4)):
    claims = [True] * 5
    slopes = {}
    for a in range(-3, 4):
        for b in range(-3, 4):
            for c in range(-3, 4):
                if a * b * c and -a * b > 0 and -c * b < 0 and -c * a > 0:
                    fourth = any(-a * x - c != 0 and (-a * x - c) / b < 0 for x in (0.01, 0.02))
                    slopes.setdefault(a, set()).add(-a / b)
                    now = (a * c > 0, c / b > 0, not fourth, True, c > 0)
                    claims = [p and q for p, q in zip(claims, now)]
    claims[3] = all(len(v) == 1 for v in slopes.values())
    true = [k for k, i in enumerate(o, 1) if claims[i]]
    return true[0] if len(true) == 1 else None

