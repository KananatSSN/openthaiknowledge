"""r(t) = sec t i + cot t j + tan t k of ข้อ 38–39, with its derivatives worked by hand."""

import math


def r(t):
    return (1 / math.cos(t), 1 / math.tan(t), math.tan(t))


def velocity(t):
    s, c = 1 / math.cos(t), 1 / math.sin(t)
    return (s * math.tan(t), -c * c, s * s)


def acceleration(t):
    s, c = 1 / math.cos(t), 1 / math.sin(t)
    tn = math.tan(t)
    return (s * tn * tn + s ** 3, 2 * c * c / tn, 2 * s * s * tn)
