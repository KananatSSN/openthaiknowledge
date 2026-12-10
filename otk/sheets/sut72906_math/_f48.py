"""f(x, y, z) = (x + 1)/(x + z) − y² of ข้อ 48–50 and its gradient worked by hand."""


def f(x, y, z):
    return (x + 1) / (x + z) - y * y


def grad(p):
    x, y, z = p
    w = (x + z) ** 2
    return ((z - 1) / w, -2 * y, -(x + 1) / w)


def grad_numeric(p, h=1e-6):
    out = []
    for i in range(3):
        up, dn = list(p), list(p)
        up[i] += h
        dn[i] -= h
        out.append(round((f(*up) - f(*dn)) / (2 * h), 9))
    return tuple(out)
