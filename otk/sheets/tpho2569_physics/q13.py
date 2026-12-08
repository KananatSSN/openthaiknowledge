"""Theory 2 e: hydrodynamic momentum density is parabolic, zero at the edges, against E (choice index).

field is the signed x component of E (V/m).
"""

from ._graphene import E, PROFILES, classify, dirichlet


def solve(field=1000.0, nu=0.3):
    return PROFILES.index("parabolic_against_field")


def check(field=1000.0, nu=0.3):
    # nu Pi'' = n e E with Pi = 0 at the edges; classify the grid solution.
    ys, momentum = dirichlet(lambda y: 1e16 * E * field / nu, 1e-6, n=200)
    return classify(ys, momentum, 1 if field > 0 else -1)


PARAMS = {"field": 1000.0, "nu": 0.3}
VARIANTS = [{"field": -500.0, "nu": 0.1}, {"field": 2000.0, "nu": 0.5}, {"field": -100.0, "nu": 0.2}]
ANSWER = solve(**PARAMS)
