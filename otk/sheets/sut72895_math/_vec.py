"""Hand-written vector algebra for ``solve`` (``check`` uses numpy)."""


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def sub(u, v):
    return tuple(a - b for a, b in zip(u, v))


def scale(k, u):
    return tuple(k * a for a in u)


def parallel(u, v):
    return all(abs(c) < 1e-12 for c in cross(u, v))
