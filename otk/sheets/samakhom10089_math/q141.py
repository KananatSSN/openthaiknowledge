"""ข้อ 141 — f′ = −(4/3)(x − 1)^(1/3) is positive before 1 and negative after it: a relative maximum f(1) = 2.

``check`` samples f; s is the sign in front of the power."""
PARAMS = {'s': -1}
ANSWER = '2'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '2' if s < 0 else '3, 4'


def check(s=-1):
    def f(x):
        return 2 + s * abs(x - 1) ** (4 / 3)

    def goes(a, b, sign):
        ys = [f(a + (b - a) * k / 500) for k in range(501)]
        return all(sign * (q - p) > 0 for p, q in zip(ys, ys[1:]))
    near = [f(1 + k / 1000) for k in range(-50, 51) if k]
    good = (goes(0, 50, 1), f(1) == 2 and max(near) < 2, goes(-50, 0, -1), f(1) == 2 and min(near) > 2)
    return ', '.join(k for k, ok in zip('1234', good) if ok)
