"""Theory 2 b: Ohmic momentum density is uniform across the width and points against E (choice index).

field is the signed x component of E (V/m).
"""

from ._graphene import E, PROFILES, classify


def solve(field=1000.0, tau_ps=0.5):
    return PROFILES.index("uniform_against_field")


def check(field=1000.0, tau_ps=0.5):
    # Pi = -n e E tau at every y: build it point by point and classify.
    ys = [i / 100 - 0.5 for i in range(101)]
    momentum = [-1e16 * E * field * tau_ps * 1e-12 for _ in ys]
    return classify(ys, momentum, 1 if field > 0 else -1)


PARAMS = {"field": 1000.0, "tau_ps": 0.5}
VARIANTS = [{"field": -500.0, "tau_ps": 1.0}, {"field": 2000.0, "tau_ps": 0.2}, {"field": -100.0, "tau_ps": 2.0}]
ANSWER = solve(**PARAMS)
