"""What the allele, gamete, hair, four-o'clock and rabbit plates show.

Drawn by ``otk.pictures.progeny_pictures``. A question reads its answer from the same spec the
picture is drawn from. A genotype is a tuple of genes, each a pair of alleles.
"""

from __future__ import annotations

from itertools import product

from .molecule_diagrams import balanced

IDEAS = {"versions": "two forms of one gene", "pairs": "two copies in a body cell", "gamete": "one copy in a gamete", "masking": "one form hides the other"}
#: Pairs of genes an F1 plant is heterozygous for.
PAIRS = {"two": 2, "three": 3, "four": 4, "five": 5}
#: Hair C (curly) and S (straight) blend; an ear lobe E hides e.
FAMILIES = {"all_wavy": ("CC EE", "SS ee"), "half_wavy": ("CS Ee", "SS Ee"), "new_look": ("CC ee", "CS Ee"), "all_straight": ("SS Ee", "SS Ee")}
#: Flowers R (red) and W (white) blend; tall T hides short t.
FLOWERS = {"four": ("RW Tt", "WW tt"), "six": ("RW Tt", "RW Tt"), "two": ("RR tt", "WW Tt"), "one": ("RR TT", "WW tt")}
#: Rabbit coats, strongest first: brown +, chinchilla k, Himalayan h, white c.
COATS = ("+", "k", "h", "c")
RABBITS = {"all_brown": ("++", "kk"), "three": ("+h", "kh"), "white_quarter": ("+c", "kc"), "half_pale": ("hc", "kh")}


def offspring(mother: str, father: str) -> list[tuple[str, ...]]:
    """Every equally likely child of two parents, gene by gene."""
    per_gene = [["".join(sorted(a + b)) for a in m for b in f] for m, f in zip(mother.split(), father.split())]
    return list(product(*per_gene))


def looks(child: tuple[str, ...]) -> tuple[str, bool]:
    """What shows: the blending pair as it is, and whether the second gene's strong form shows."""
    return child[0], child[1][0].isupper()


def coat(pair: str) -> str:
    """The coat that shows."""
    return min(pair, key=COATS.index)


IDEA_PANELS = balanced("pea_allele_ideas", tuple(IDEAS))
GAMETE_PANELS = balanced("gamete_counts", tuple(PAIRS))
LOBE_PANELS = balanced("hair_and_lobes", tuple(FAMILIES))
FLOWER_CROSS_PANELS = balanced("four_oclock_crosses", tuple(FLOWERS))
RABBIT_PANELS = balanced("rabbit_coat_crosses", tuple(RABBITS))
