"""Geometric sequence through r_i and r_j with a real ratio (odd j − i allows a negative ratio)."""


def ratio(i, ri, j, rj):
    q = rj / ri
    root = abs(q) ** (1 / (j - i))
    return -root if q < 0 else root


def terms(i, ri, j, rj, count=400):
    rho = ratio(i, ri, j, rj)
    t = ri / rho ** (i - 1)
    out = []
    for _ in range(count):
        out.append(t)
        t *= rho
    return out
