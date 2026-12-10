"""Theory 1 f: for alpha >> 1, beta* = gamma maximises power, so eta* = 1 - 1/gamma (2/5 for gamma = 5/3).

The source fixes gamma = 5/3; other gammas generalise the same maximisation.
"""

from ._engine import maximise


def solve(gamma=5 / 3):
    return 1 - 1 / gamma


def check(gamma=5 / 3):
    k = 1 / (gamma - 1)
    # f(beta) ~ (1 - 1/beta) / beta^k when alpha >> 1 (alpha only scales f).
    beta = maximise(lambda b: (1 - 1 / b) / b ** k, 1.0001, 50.0)
    return 1 - 1 / beta


PARAMS = {"gamma": 5 / 3}
VARIANTS = [{"gamma": 7 / 5}, {"gamma": 4 / 3}, {"gamma": 9 / 7}]
TOL = 1e-7
ANSWER = solve(**PARAMS)
