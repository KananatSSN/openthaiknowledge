"""Q10: which statement about breaking down food molecules is wrong? The one that
cuts fatty acids one carbon at a time (ค): beta oxidation removes two at a time.

The generator asks for the acetyl CoA made and the rounds needed."""


def solve(carbons=16):
    return carbons // 2, carbons // 2 - 1


def check(carbons=16):
    """Cut two carbons off per round until the last piece is itself a two-carbon unit."""
    left, acetyl, rounds = carbons, 0, 0
    while left > 2:
        left, acetyl, rounds = left - 2, acetyl + 1, rounds + 1
    return acetyl + 1, rounds


PARAMS = {"carbons": 16}
VARIANTS = [{"carbons": 4}, {"carbons": 12}, {"carbons": 22}]
ANSWER = solve(**PARAMS)
