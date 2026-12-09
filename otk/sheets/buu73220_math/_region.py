"""The shaded region of ข้อ 10–11: below the line y = b − m x (m = 2, b = 3), above y = x² for x from the left meeting point
x₀ (x² + m x − b = 0, x₀ = −3) to 0, and above the x-axis from 0 to x₁ = b/m.

``top``/``bottom`` give the boundary curves; ``pieces`` the x-intervals with their bottoms.
"""

import math


def meet(m, b):
    return (-m - math.sqrt(m * m + 4 * b)) / 2


def top(m, b, x):
    return b - m * x


def pieces(m, b):
    return ((meet(m, b), 0.0, lambda x: x * x), (0.0, b / m, lambda x: 0.0))
