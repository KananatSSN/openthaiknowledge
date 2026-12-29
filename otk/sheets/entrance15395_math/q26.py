"""ข้อ 26 — (1/x − 1/(x + h))/h = 1/(x(x + h)).

``check`` compares the options for several x and h."""
PARAMS = {'s': -1}                              # f(x) = s/x
ANSWER = '2'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '2' if s == -1 else 'ไม่มี'


def check(s=-1):
    opts = (lambda x, h: (-2 * x - h) / (h * x * (x + h)), lambda x, h: 1 / (x * (x + h)),
            lambda x, h: (2 * x + h) / (h * x * (x + h)), lambda x, h: 1 / x ** 2)
    P = ((1, 1), (2, 0.5), (-3, 1), (4, -1))
    return ', '.join(str(i) for i, o in enumerate(opts, 1)
                     if all(abs(o(x, h) - (s / (x + h) - s / x) / h) < 1e-9 for x, h in P)) or 'ไม่มี'
