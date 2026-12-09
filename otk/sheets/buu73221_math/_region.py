"""The region of ข้อ 13–14: between y = c − x² (top) and y = m x − 1 (bottom) from the y-axis to their meeting point x₁
(c = 3, m = 3: x² + m x − (c + 1) = 0, x₁ = 1)."""

import math


def meet(c, m):
    return (-m + math.sqrt(m * m + 4 * (c + 1))) / 2
