"""What the pea-cross, hand-pollination, Punnett-square, seed-tray and pen-box plates show.

Drawn by ``otk.pictures.mendel_pictures``. A question reads its answer from the same spec
the picture is drawn from.
"""

from __future__ import annotations

from itertools import product

from .process_diagrams import marked

PEA_PLANTS = ("purple_parent", "white_parent", "first_generation", "white_grandchild")
POLLINATION_STEPS = ("cut_anthers", "brush_pollen", "cover_flower", "ripe_pod")

#: Parents' genotypes; A is yellow over green, B is round over wrinkled.
SQUARES = {"one_gene": ("Aa", "Aa"), "one_gene_test": ("Aa", "aa"), "two_genes": ("AaBb", "AaBb"),
           "two_gene_test": ("AaBb", "aabb")}

#: Parents of the sixteen seeds in each tray.
TRAYS = {"three_to_one": ("Aa", "Aa"), "half": ("Aa", "aa"), "nine_three": ("AaBb", "AaBb"),
         "all_yellow": ("AA", "aa")}

#: Pens in each of two boxes, by colour.
PEN_BOXES = {"one_of_each": (("red", "blue"), ("red", "blue")), "single_pair": (("black",), ("black",)),
             "pairs_together": (("red", "red"), ("blue", "blue")), "uneven": (("black",) * 3, ("black",))}


def gametes(genotype: str) -> list[str]:
    """The different gametes, dominant first."""
    pairs = [genotype[k:k + 2] for k in range(0, len(genotype), 2)]
    return list(dict.fromkeys("".join(pick) for pick in product(*pairs)))


def child(first: str, second: str) -> str:
    return "".join("".join(sorted(pair)) for pair in zip(first, second))


def looks(genotype: str) -> tuple[bool, bool]:
    """(yellow?, round?)"""
    return "A" in genotype, "B" in genotype or len(genotype) == 2


def tray(name: str) -> list[tuple[bool, bool]]:
    """Sixteen seeds in exactly the expected shares."""
    one, two = (gametes(parent) for parent in TRAYS[name])
    seeds = [looks(child(a, b)) for a in one for b in two]
    return sorted(seeds * (16 // len(seeds)), reverse=True)


CROSS_PLATES = marked("pea_cross", PEA_PLANTS)
POLLINATION_PANELS = marked("hand_pollination", POLLINATION_STEPS)
SQUARE_PANELS = marked("punnett_squares", tuple(SQUARES))
TRAY_PANELS = marked("seed_trays", tuple(TRAYS))
PEN_PANELS = marked("pen_boxes", tuple(PEN_BOXES))
