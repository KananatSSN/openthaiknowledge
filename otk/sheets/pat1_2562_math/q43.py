"""ข้อ 43 — 100 is in A (100 = 1 + 3·33), so h gives 503; 503 is not, giving 499; 499 is, giving 2498.

A is the set of terms 1, 4, 7, …. ``check`` lists those terms and inverts g by search."""
PARAMS = {'x': 100, 'times': 3}
ANSWER = 2498
VARIANTS = [{'x': 50}, {'x': 7, 'times': 4}, {'x': 12, 'times': 5}]


def solve(x, times):
    for _ in range(times):
        x = 5 * x + 3 if x > 0 and x % 3 == 1 else x - 4
    return x


def check(x, times):
    terms = {1 + 3 * k for k in range(20000)}
    h = lambda t: 5 * t + 3 if t in terms else next(u for u in range(t - 10, t + 10) if u + 4 == t)
    for _ in range(times):
        x = h(x)
    return x
