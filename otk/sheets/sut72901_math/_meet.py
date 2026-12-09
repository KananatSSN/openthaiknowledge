"""Line (point + t·direction) against the plane n • x = e: by hand, and by bisection on the signed residual."""


def by_hand(point, direction, n, e):
    t = (e - sum(a * b for a, b in zip(n, point))) / sum(a * b for a, b in zip(n, direction))
    return tuple(p + t * d for p, d in zip(point, direction))


def by_bisection(point, direction, n, e):
    def g(t):
        return sum(a * (p + t * d) for a, p, d in zip(n, point, direction)) - e

    lo, hi = -1e3, 1e3
    if g(lo) > g(hi):
        lo, hi = hi, lo
    for _ in range(300):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
    t = (lo + hi) / 2
    return tuple(p + t * d for p, d in zip(point, direction))
