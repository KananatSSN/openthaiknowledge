"""What the dominant-share, allele-tile, ratio, flower-grid and prime-pair plates show.

Drawn by ``otk.pictures.offspring_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Traits both parents are hybrid for, with the young out of 256 that show every dominant look.
SHARES = {"one": 192, "two": 144, "three": 108, "four": 81}
TILES = {"none": "aaBBccDD", "single": "AABbCCdd", "double": "AaBBCcDD", "triple": "AaBbCCDd"}
RATIOS = {"tri": (27, 9, 9, 9, 3, 3, 3, 1), "di": (9, 3, 3, 1), "test": (1, 1, 1, 1), "blend": (1, 2, 1)}
#: Grids of 16 young: (colour blends in hybrids, petal width blends in hybrids).
GRIDS = {"neither": (False, False), "colour": (True, False), "both": (True, True), "first": (None, None)}
#: Crosses for three genes: for each gene, the two parents' plain alleles out of two.
PRIMES = {"two": ((1, 2), (2, 2), (2, 2)), "four": ((1, 2), (1, 2), (2, 2)), "six": ((1, 2), (1, 1), (2, 2)), "nine": ((1, 1), (1, 1), (2, 2))}

SHARE_PANELS = balanced("dominant_in_all", tuple(SHARES))
TILE_PANELS = balanced("allele_tiles", tuple(TILES))
RATIO_PANELS = balanced("ratio_bars", tuple(RATIOS))
GRID_PANELS = balanced("flower_grids", tuple(GRIDS))
PRIME_PANELS = balanced("prime_pairs", tuple(PRIMES))


def grid_looks(name: str) -> list[tuple[int, int]]:
    """Looks of the 16 young as (colour 0-2, petal width 0-2); 2 is the full dominant look."""
    blend_colour, blend_width = GRIDS[name]
    if blend_colour is None:
        return [(2, 2)] * 16
    show = lambda n, blend: n if blend else (2 if n else 0)
    gametes = [(a, b) for a in (1, 0) for b in (1, 0)]
    return [(show(p + r, blend_colour), show(q + s, blend_width)) for p, q in gametes for r, s in gametes]


def prime_kinds(name: str) -> int:
    """Different genotypes among the young."""
    kinds = 1
    for one, two in PRIMES[name]:
        side = lambda n: {2: (1,), 1: (0, 1), 0: (0,)}[n]
        kinds *= len({a + b for a in side(one) for b in side(two)})
    return kinds
