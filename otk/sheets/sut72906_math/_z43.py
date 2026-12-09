"""z = 2xy³ + 3x²/y of ข้อ 43–45 with its partial derivatives worked by hand."""


def z(x, y):
    return 2 * x * y ** 3 + 3 * x * x / y


def zx(x, y):
    return 2 * y ** 3 + 6 * x / y


def zy(x, y):
    return 6 * x * y * y - 3 * x * x / (y * y)
