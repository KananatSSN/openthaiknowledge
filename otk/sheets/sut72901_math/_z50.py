"""z = 2x³y + 3xy² of ข้อ 50–52, with its partial derivatives worked by hand."""


def z(x, y):
    return 2 * x ** 3 * y + 3 * x * y * y


def zx(x, y):
    return 6 * x * x * y + 3 * y * y


def zy(x, y):
    return 2 * x ** 3 + 6 * x * y
