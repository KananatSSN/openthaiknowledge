"""ข้อ 19 — x and f(x) have one sign, and |y| = |x|/(1 + |x|) gives |x| = |y|/(1 − |y|).

``check`` tests f(option) = x."""
PARAMS = {'s': 1}                               # f(x) = x/(1 + s|x|)
ANSWER = '2'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '2' if s == 1 else '3'


def check(s=1):
    def f(x):
        return x / (1 + s * abs(x))
    opts = (lambda x: x / (1 - x), lambda x: x / (1 - abs(x)), lambda x: x / (1 + abs(x)), lambda x: x / (1 + x))
    X = [k / 20 for k in range(-9, 10)]
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(abs(1 + s * abs(o(x))) > 1e-9 and abs(f(o(x)) - x) < 1e-9 for x in X))
