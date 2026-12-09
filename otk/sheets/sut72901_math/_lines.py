"""Lines as (point, direction): same line by hand (``same``) or by numpy least squares (``same_numeric``)."""

import numpy as np


def _parallel(u, v):
    c = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    return all(abs(x) < 1e-12 for x in c)


def same(option, point, direction):
    q, d = option
    diff = tuple(a - b for a, b in zip(q, point))
    return _parallel(d, direction) and (all(abs(x) < 1e-12 for x in diff) or _parallel(diff, direction))


def same_numeric(option, point, direction):
    """Two points of the option lie on the target line."""
    q, d = (np.array(x, dtype=float) for x in option)
    p, e = np.array(point, dtype=float), np.array(direction, dtype=float)
    for t in (0.0, 1.0):
        x = q + t * d
        (s,), *_ = np.linalg.lstsq(e.reshape(3, 1), x - p, rcond=None)
        if not np.allclose(p + s * e, x, atol=1e-9):
            return False
    return True


def matching(options, point, direction, numeric=False):
    test = same_numeric if numeric else same
    return tuple(k for k, opt in options.items() if test(opt, point, direction))
