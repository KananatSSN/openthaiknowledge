"""ข้อ 20 — 3b + 4s = 120 and 5b + s = 115 give b = 20 and s = 15: a bunch of bananas costs 5 more than a pomelo (option 2).

The answer is banana − pomelo. ``check`` tries prices."""

PARAMS = {'e1': (3, 4, 120), 'e2': (5, 1, 115)}
ANSWER = 5
VARIANTS = [{'e1': (3, 4, 110), 'e2': (5, 1, 70)}, {'e1': (3, 4, 115), 'e2': (5, 1, 135)}, {'e1': (2, 3, 85), 'e2': (4, 1, 95)}]
NOTE = 'Variants keep the prices whole.'


def solve(e1=(3, 4, 120), e2=(5, 1, 115)):
    import numpy as np
    b, s = np.linalg.solve([e1[:2], e2[:2]], [e1[2], e2[2]])
    v = b - s
    return int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)


def check(e1=(3, 4, 120), e2=(5, 1, 115)):
    for b in range(1, 200):
        for s in range(1, 200):
            if e1[0] * b + e1[1] * s == e1[2] and e2[0] * b + e2[1] * s == e2[2]:
                return b - s
    return None
