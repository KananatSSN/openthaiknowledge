"""ข้อ 37 — |x| − x ≥ 0, and (|x| − x)² = 2x² − 2x|x|.

``check`` compares the options at many numbers."""
PARAMS = {'sign': -1}                           # g(|x| + sign · x)
ANSWER = '4'
VARIANTS = [{'sign': 1}]


def solve(sign=-1):
    return '4' if sign < 0 else 'ไม่มี'         # 2x(|x| + x) is not listed


def check(sign=-1):
    def g(x):
        return x * x if x >= 0 else -x
    xs = [k / 4 for k in range(-20, 21)]
    options = (lambda x: x * (abs(x) - x), lambda x: x * (x - abs(x)), lambda x: 2 * x * (abs(x) - x), lambda x: 2 * x * (x - abs(x)))
    return ', '.join(str(i) for i, o in enumerate(options, 1) if all(o(x) == g(abs(x) + sign * x) for x in xs)) or 'ไม่มี'
