"""Antiderivative options: does an option differ from a known antiderivative by a constant? (``solve``)
Does its numeric derivative equal the integrand? (``check``)"""


def by_constant(options, antiderivative, xs):
    out = []
    for k, g in options.items():
        diffs = [g(x) - antiderivative(x) for x in xs]
        if max(diffs) - min(diffs) < 1e-9:
            out.append(k)
    return tuple(out)


def by_derivative(options, integrand, xs, h=1e-6):
    out = []
    for k, g in options.items():
        if all(abs((g(x + h) - g(x - h)) / (2 * h) - integrand(x)) < 1e-6 * max(1, abs(integrand(x))) for x in xs):
            out.append(k)
    return tuple(out)
