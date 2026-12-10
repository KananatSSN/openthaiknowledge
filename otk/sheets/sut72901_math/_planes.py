"""Planes as n • x = e: same plane by hand (proportional (n, e)) or numerically (three target points satisfy it)."""


def same(option, normal, rhs):
    m, e = option
    c = [(a, b) for a, b in zip(m + (e,), tuple(normal) + (rhs,))]
    ratio = next((a / b for a, b in c if b != 0), None)
    return ratio is not None and all(abs(a - ratio * b) < 1e-9 for a, b in c)


def through(option, points):
    m, e = option
    return all(abs(sum(a * b for a, b in zip(m, p)) - e) < 1e-9 for p in points)
