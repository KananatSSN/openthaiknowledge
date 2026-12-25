"""Q29: how does the liver steady the blood sugar? By running glycogen <-> glucose
either way (ก). Insulin comes from the pancreas, and bile has no part in it.

The generator marks a high and a low point on a curve; the answer is the hormone
and the liver's reaction there."""

NORMAL = (70, 100)                  # mg/dL, fasting


def solve(level=160):
    """The hormone and the liver's work at this level; None inside the normal range."""
    low, high = NORMAL
    if level > high:
        return ("insulin", "stores")
    return ("glucagon", "releases") if level < low else None


def check(level=160):
    """Pick the one hormone whose effect on the liver brings the level nearer to normal."""
    target = sum(NORMAL) / 2
    change = {("insulin", "stores"): -1, ("glucagon", "releases"): 1}
    if level in range(NORMAL[0], NORMAL[1] + 1):
        return None
    fits = [pair for pair, step in change.items()
            if abs(level + step - target) < abs(level - target)]
    return fits[0] if len(fits) == 1 else None


PARAMS = {"level": 160}
VARIANTS = [{"level": 55}, {"level": 130}, {"level": 62}]
ANSWER = solve(**PARAMS)
