"""ข้อ 36 — r⁻¹ is y = x² + 1 and s⁻¹ is y = |x|; (x² + 1)² + 1 is not x² + 1.

``check`` compares the compositions at many numbers."""
PARAMS = {'c': 1}                               # x = y² + c
ANSWER = '3'
VARIANTS = [{'c': -1}]


def solve(c=1):
    # c = −1: |x² − 1| is not x² − 1, so 1 fails as well
    return '3' if c > 0 else '1, 3'


def check(c=1):
    def r(x):
        return x * x + c
    xs = [k / 4 for k in range(-20, 21)]
    truth = (all(r(abs(x)) == abs(r(x)) for x in xs), all(r(abs(x)) == r(x) for x in xs), all(r(r(x)) == r(x) for x in xs),
             all(abs(abs(x)) == abs(x) for x in xs))
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if not t)
