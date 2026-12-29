"""ข้อ 29 — x = 0 gives y² + 2by + c = 0 with two roots, so b² > c; y = 0 gives no root, so a² < c.

``cuts`` says whether the circle cuts the X axis and the Y axis twice. The answer is the number of the choice.
``check`` compares the centre (−a, −b) and the radius over many circles."""
PARAMS = {'cuts': (False, True)}
ANSWER = '3'
VARIANTS = [{'cuts': (True, True)}, {'cuts': (True, False)}, {'cuts': (False, False)}]


def solve(cuts=(False, True)):
    return {(True, True): '1', (True, False): '2', (False, True): '3', (False, False): '4'}[tuple(cuts)]


def check(cuts=(False, True)):
    seen = set()
    for a in range(-6, 7):
        for b in range(-6, 7):
            for c in range(-20, 50):
                r2 = a * a + b * b - c
                if r2 <= 0 or c in (a * a, b * b):
                    continue
                if (r2 > b * b, r2 > a * a) == tuple(cuts):     # distance to the X axis is |b|, to the Y axis |a|
                    seen.add((a * a > c, b * b > c))
    (case,) = seen
    return str([(True, True), (True, False), (False, True), (False, False)].index(case) + 1)
