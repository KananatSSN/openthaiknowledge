"""a⟨x, y, −1⟩ − b⟨y, 2, x + y⟩ = ⟨0, −y, 1 − 6x⟩ (a = 2, b = 3), from its first two components:
(a − 0)x − b y = 0 and (a + 1)y = 2b. The third component, −a − b(x + y) = 1 − 6x, is a consistency check."""

import numpy as np


def by_hand(a, b):
    y = 2 * b / (a + 1)
    x = b * y / a
    return x, y


def by_numpy(a, b):
    """Least squares on all three components (exact when the system is consistent)."""
    m = np.array([[a, -b], [0.0, a + 1], [6.0 - b, -b]])
    rhs = np.array([0.0, 2 * b, 1 + a])
    (x, y), *_ = np.linalg.lstsq(m, rhs, rcond=None)
    return float(x), float(y)
