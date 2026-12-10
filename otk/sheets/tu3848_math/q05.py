"""ข้อ 5 — subtracting 1 from each fraction leaves (333 − x) times a sum of positive reciprocals, so x = 333 and |x − 111| = 222.

The answer is |x − shift|. ``check`` finds the root numerically."""

PARAMS = {'nums': (567, 678, 789), 'dens': (234, 345, 456), 'shift': 111}
ANSWER = 222
VARIANTS = [{'nums': (500, 611, 722)}, {'shift': 300}, {'nums': (634, 745, 856), 'shift': 0}]
TOL = 1e-6


def solve(nums=(567, 678, 789), dens=(234, 345, 456), shift=111):
    diffs = {n - d for n, d in zip(nums, dens)}
    assert len(diffs) == 1
    return abs(diffs.pop() - shift)


def check(nums=(567, 678, 789), dens=(234, 345, 456), shift=111):
    f = lambda x: sum((x * x + x + n) / (x * x + 2 * x + d) for n, d in zip(nums, dens)) - 3
    xs = [x for x in range(-2000, 3000) if f(x) == 0 or f(x) * f(x + 1) < 0]
    lo, hi = xs[0], xs[0] + 1
    for _ in range(80):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    v = abs(lo - shift)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
