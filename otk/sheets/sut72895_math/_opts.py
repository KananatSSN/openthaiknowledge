"""Options that are functions: equal up to a constant (``solve``) or by numeric derivative (``check``)."""


def by_constant(options, antiderivative, xs):
    out = []
    for k, g in options.items():
        diffs = [g(x) - antiderivative(x) for x in xs]
        if max(diffs) - min(diffs) < 1e-9:
            out.append(k)
    return tuple(out)


def by_derivative(options, integrand, xs, h=1e-6):
    return tuple(k for k, g in options.items()
                 if all(abs((g(x + h) - g(x - h)) / (2 * h) - integrand(x)) < 1e-6 * max(1, abs(integrand(x))) for x in xs))


def with_all(correct, first=(1, 2, 3), all_option=4, some_wrong=5):
    """Add the "1, 2 and 3 are all right" option, or the "some of 1–3 are wrong" one."""
    if all(k in correct for k in first):
        return tuple(sorted(set(correct) | {all_option}))
    return tuple(sorted(set(correct) | {some_wrong}))
