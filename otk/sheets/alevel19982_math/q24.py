"""ข้อ 24 — At 1 the product tends to 4·2 = 8; at −1 the sum tends to 0 from both sides; f + g is continuous on (2, 4].

The axes carry no numbers: the heights are read from the proportions of the drawing.
The answer lists the correct statements. ``check`` evaluates points close by."""

PARAMS = {'f_left': 2, 'g_left': -2, 'f_mid': 4, 'g_mid': 2}
ANSWER = 'ข, ค'
VARIANTS = [{'g_left': -1}, {'f_mid': 1, 'g_mid': 1}, {'f_left': 3, 'g_left': 1}]


def solve(f_left=2, g_left=-2, f_mid=4, g_mid=2):
    return ', '.join(k for k, t in (('ก', f_mid * g_mid == 1), ('ข', f_left + g_left == 0), ('ค', True)) if t)


def check(f_left=2, g_left=-2, f_mid=4, g_mid=2):
    def line(x, *pts):
        for (a, u), (b, v) in zip(pts, pts[1:]):
            if a <= x <= b:
                return u + (v - u) * (x - a) / (b - a)
        return 0

    def f(x):
        return line(x, (-1, f_left), (1, f_mid), (4, 1))

    def g(x):
        return line(x, (-1, g_left), (1, g_mid), (4, 3))
    e = 1e-7
    first = all(abs(f(x) * g(x) - 1) < 1e-5 for x in (1 - e, 1 + e))
    second = all(abs(f(x) + g(x)) < 1e-5 for x in (-1 - e, -1 + e))
    third = all(abs(f(x) + g(x) - f(x - e) - g(x - e)) < 1e-5 for x in (2 + i / 50 for i in range(1, 101)))
    return ', '.join(k for k, t in (('ก', first), ('ข', second), ('ค', third)) if t)
