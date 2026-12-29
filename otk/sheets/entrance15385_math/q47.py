"""ข้อ 47 — at −1 both sides are −½; at 3 the sides are 3½ and 1½.

``check`` compares values close to both points."""
PARAMS = {'last': 1.5}
ANSWER = '2'
VARIANTS = [{'last': 3.5}]


def solve(last=1.5):
    return '1' if last == 3.5 else '2'


def check(last=1.5):
    def f(x):
        return 1 / (x - 1) if x < -1 else x + 0.5 if x <= 3 else last
    broken = tuple(p for p in (-1, 3) if max(abs(f(p + 1e-6) - f(p)), abs(f(p - 1e-6) - f(p))) > 1e-4)
    return {(): '1', (3,): '2', (-1,): '3', (-1, 3): '4'}[broken]
