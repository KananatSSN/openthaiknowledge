"""ข้อ 140 — f jumps from −3 to 3 at −1, and is constant near 0, so it is continuous there: both statements are false.

``check`` compares one-sided values; p is the point in statement 2."""
PARAMS = {'p': 0}
ANSWER = 'ไม่มี'
VARIANTS = [{'p': -1}]


def solve(p=0):
    return '2' if p == -1 else 'ไม่มี'


def check(p=0):
    def f(x):
        return 3 * abs(x + 1) / (x + 1) if x != -1 else 3

    def continuous(c):
        return all(abs(f(c + h) - f(c)) < 1e-3 for h in (1e-6, -1e-6))
    return ', '.join(k for k, ok in (('1', continuous(-1)), ('2', not continuous(p))) if ok) or 'ไม่มี'
