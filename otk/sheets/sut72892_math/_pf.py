"""(px² + qx + s)/((x − r)(x² + βx + γ)) = A/(x − r) + (Bx + C)/(x² + βx + γ), and its antiderivative."""

import math


def decompose(num, r, beta, gamma):
    """A from the cover-up at r, B from the x² coefficient, C from the constant term."""
    p, q, s = num
    a = (p * r * r + q * r + s) / (r * r + beta * r + gamma)
    b = p - a
    c = (a * gamma - s) / r
    return a, b, c


def antiderivative(num, r, beta, gamma, x):
    a, b, c = decompose(num, r, beta, gamma)
    m = math.sqrt(gamma - beta * beta / 4)
    k = c - b * beta / 2
    return (a * math.log(abs(x - r)) + b / 2 * math.log(x * x + beta * x + gamma)
            + k / m * math.atan((x + beta / 2) / m))
