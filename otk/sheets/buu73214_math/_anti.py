"""Antiderivatives checked by quadrature: ∫ₐˣ f is computed at sample points by Gauss quadrature and projected on the
claimed basis plus a constant; the basis coefficients are the check's answer."""

from otk.sheets._shared.calculus import gauss, project


def fit(integrand, basis, a, xs):
    values = [gauss(integrand, a, x) for x in xs]
    return project(xs, values, list(basis) + [lambda x: 1.0])[:-1]
