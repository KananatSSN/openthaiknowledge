"""Constants supplied in TPhO 2566 theory problem 3 (SI)."""

EPS0 = 8.854e-12
E = 1.602e-19
M = 9.11e-31
H = 6.626e-34
HBAR = 1.055e-34
KB = 1.38e-23
VF = 1.15e6


def bisect_increasing(f, lo, hi):
    for _ in range(100):
        mid = (lo + hi) / 2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2
