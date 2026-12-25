"""ข้อ 33 — |z| = |z − (1 − i)| gives x − y = 1; (1 − 2i)/(3 − i) = (1 − i)/2 makes the real part (x + y)/2 = 0. So
z = ½ − ½i, 2z + 1 = 2 − i and the value is 5.

p is the point 1 − i and w the pair (1 − 2i, 3 − i). ``check`` treats both conditions as linear equations in x and y."""
PARAMS = {'p': 1 - 1j, 'w': (1 - 2j, 3 - 1j)}
ANSWER = 5
VARIANTS = [{'p': 2 + 1j}, {'w': (2 + 1j, 1 - 1j)}, {'p': 3 - 2j, 'w': (1 + 4j, 2 + 1j)}]


def solve(p, w):
    d = 1j * (w[0] / w[1]).conjugate()                   # z = sd makes the quotient imaginary
    s = abs(p) ** 2 / (2 * (d * p.conjugate()).real)
    return abs(2 * s * d + 1) ** 2


def check(p, w):
    first = lambda z: abs(z) ** 2 - abs(z - p) ** 2
    second = lambda z: (w[0] * z / w[1]).real
    rows = [(f(1) - f(0), f(1j) - f(0), -f(0)) for f in (first, second)]
    (a, b, r), (c, d, s) = rows
    den = a * d - b * c
    z = complex((r * d - b * s) / den, (a * s - r * c) / den)
    assert abs(abs(z) - abs(z - p)) < 1e-9 and abs(second(z)) < 1e-9
    return abs(2 * z + 1) ** 2
