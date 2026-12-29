"""What the fly-tally, test-cross, X-chromosome cross and chicken-feather plates show.

Drawn by ``otk.pictures.pairing_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Second generation: (black males, yellow males, black females, yellow females) of sixteen.
TALLIES = {"sex_changes_it": (6, 2, 2, 6), "same_in_both": (6, 2, 6, 2), "on_the_x": (4, 4, 8, 0), "males_only": (6, 2, 0, 8)}
#: Test-cross offspring of ten: (AB, Ab, aB, ab).
TESTCROSS = {"free": (5, 5, 5, 5), "near": (8, 2, 2, 8), "locked": (10, 0, 0, 10), "swapped": (2, 8, 8, 2)}
#: Parents: (mother's two X, father's X); True carries the dominant short-leg allele.
COUPLES = {"mixed_short": ((True, False), True), "mixed_long": ((True, False), False), "long_short": ((False, False), True), "short_long": ((True, True), False)}
#: Long feathers of (HH, Hh, hh) cocks, then of (HH, Hh, hh) hens.
FEATHERS = {"limited": ((False, False, True), (False, False, False)), "influenced": ((False, True, True), (False, False, True)),
            "plain": ((False, False, True), (False, False, True)), "dominant": ((True, True, False), (True, True, False))}

TALLY_PANELS = balanced("fly_tallies", tuple(TALLIES))
TESTCROSS_PANELS = balanced("testcross_bars", tuple(TESTCROSS))
COUPLE_PANELS = balanced("short_leg_couples", tuple(COUPLES))
FEATHER_PANELS = balanced("chicken_feathers", tuple(FEATHERS))


def short_legs(name: str) -> tuple[int, int]:
    """Short-legged daughters and sons, each of two."""
    mother, father = COUPLES[name]
    return sum(x or father for x in mother), sum(mother)


def recombinants(name: str) -> int:
    """Percent of offspring that carry the less common pairings."""
    counts = TESTCROSS[name]
    outer, inner = counts[0] + counts[3], counts[1] + counts[2]
    return 100 * min(outer, inner) // (outer + inner)
