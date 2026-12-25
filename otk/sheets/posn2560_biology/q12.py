"""Q12: the formula of Glu-Glu-Gal-Glu-Gal-Gal. Six C6H12O6 less five H2O is
C36H62O31, the paper's option ข."""


def solve(units=6):
    return 6 * units, 12 * units - 2 * (units - 1), 6 * units - (units - 1)


def check(units=6):
    """Build the chain: each new sugar loses H, the chain loses OH."""
    c, h, o = 6, 12, 6
    for _ in range(units - 1):
        c, h, o = c + 6, (h - 1) + (12 - 1), (o - 1) + 6
    return c, h, o


PARAMS = {"units": 6}
VARIANTS = [{"units": 2}, {"units": 4}, {"units": 9}]
ANSWER = solve(**PARAMS)
