"""ข้อ 17 — f(x) = (x + 1)² − 3 falls to −3 at x = −1 and ends at 6, so (1) is right; it rises on [−1, 1), so (3) is right.

``check`` lists the values."""
PARAMS = {'left': -3}                           # left < x ≤ 2
ANSWER = '(1), (3)'
VARIANTS = [{'left': 0}]


def solve(left=-3):
    return '(1), (3)' if left < -1 else 'ไม่มี'


def check(left=-3):
    n = 512
    X = [left + k / n for k in range(1, (2 - left) * n + 1)]

    def f(x):
        return x * x + 2 * x - 2
    v = [f(x) for x in X]
    h = [f(x) for x in X if -1 <= x < 1]
    whole = X[0] <= -1                          # h needs the whole of [−1, 1)
    t = (min(v) == -3 and max(v) == 6, min(v) > 1 and max(v) == 6 and abs(min(v) - 1) < 0.02, whole and len(set(h)) == len(h))
    return ', '.join(f'({i})' for i, x in enumerate(t, 1) if x) or 'ไม่มี'
