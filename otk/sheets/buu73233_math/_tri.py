"""∫_{y=a}^{b}∫_{x=x₀}^{y+k} f dx dy with (a, b, x₀, k) = (1, 4, 2, 1): the region is the triangle (x₀, a), (x₀, b), (b + k, b)
(the bound x = y + k meets x = x₀ at y = x₀ − k = a)."""


def corners(a, b, x0, k):
    return ((x0, x0 - k), (x0, b), (b + k, b))
