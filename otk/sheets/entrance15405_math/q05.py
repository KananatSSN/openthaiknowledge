"""ข้อ 5 — x = y = 3 from 2, and 27^(1/3) = 3. The others give (−1, 1), (−2, 2) and (2, 2), which fail.

``check`` searches a grid for the solutions of each pair."""
PARAMS = {'base': 27}
ANSWER = '2'
VARIANTS = [{'base': 4}]


def solve(base=27):
    P = ((-1, 1), (3, 3), (-2, 2), (2, 2))
    return ', '.join(str(i) for i, (x, y) in enumerate(P, 1) if abs(y - base ** (1 / x)) < 1e-9) or '5'


def check(base=27):
    ok = []
    for i, (s, r) in enumerate(((1, 1), (-1, 15), (1, 2), (-1, 10)), 1):
        for x in range(-20, 21):
            for y in range(-20, 21):
                if x + s * y == 0 and 2 * x + 3 * y == r and y > 0 and x and abs(y ** x - base) < 1e-9:
                    ok.append(str(i))
    return ', '.join(ok) or '5'
