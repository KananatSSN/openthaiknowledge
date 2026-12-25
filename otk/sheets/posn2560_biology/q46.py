"""Q46: which is not a trend in the evolution of animal brains? The hindbrain growing
larger and heavier (ข); it is the forebrain that grew.

The generator shows four vertebrate brains and asks for them in order of the
cerebrum's share."""

from otk.sets._support.nerve_diagrams import BRAIN_SHARES


def solve(parts=("mammal", "fish", "bird", "frog")):
    """The panel letters, from the smallest share of cerebrum to the largest."""
    return "".join(sorted("ABCD"[:len(parts)], key=lambda k: BRAIN_SHARES[parts["ABCD".index(k)]][0]))


def check(parts=("mammal", "fish", "bird", "frog")):
    """Work from everything that is not cerebrum, taking the largest remainder each time."""
    left = {letter: sum(BRAIN_SHARES[part][1:]) for letter, part in zip("ABCD", parts)}
    order = ""
    while left:
        most = max(left, key=left.get)
        order += most
        del left[most]
    return order


PARAMS = {"parts": ("mammal", "fish", "bird", "frog")}
VARIANTS = [{"parts": ("bird", "mammal", "frog", "fish")}, {"parts": ("frog", "bird", "fish", "mammal")},
            {"parts": ("fish", "bird", "mammal", "frog")}]
ANSWER = solve(**PARAMS)
