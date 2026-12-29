"""What the protein-product, mutation, beetle, pollen-barrier and hybrid plates show.

Drawn by ``otk.pictures.evolve_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

PRODUCTS = ("folded", "tangled", "intron_kept", "cut_short")
#: Coding strand, read from its 5' end, and four changed copies of it.
ORIGINAL = "ATGGAATGGCTT"
CHANGED = {"silent": "ATGGAGTGGCTT", "missense": "ATGGTATGGCTT", "nonsense": "ATGGAATGACTT", "frameshift": "ATGGGAATGGCT"}
CODONS = {"ATG": "Met", "GAA": "Glu", "GAG": "Glu", "GTA": "Val", "TGG": "Trp", "CTT": "Leu", "TGA": "stop", "GGA": "Gly", "GCT": "Ala"}
#: Beetles before and after: (green, brown) of each.
BEETLES = {"bottleneck": ((6, 6), (1, 3)), "founder": ((6, 6), (3, 0)), "selection": ((6, 6), (1, 6)), "gene_flow": ((8, 0), (8, 4))}
POLLEN_BARRIERS = ("no_tube", "opening_time", "flower_shape", "visitor_choice")
#: How well each generation grows and whether it sets seed.
HYBRIDS = {"early_death": ("dead", None), "no_seed": ("sterile", None), "weak_grandchildren": ("fit", "weak"), "no_barrier": ("fit", "fit")}


def protein(dna: str) -> tuple[str, ...]:
    """Amino acids up to a stop codon."""
    out = []
    for k in range(0, len(dna) - 2, 3):
        acid = CODONS[dna[k:k + 3]]
        if acid == "stop":
            break
        out.append(acid)
    return tuple(out)


PRODUCT_PANELS = balanced("bacterial_products", PRODUCTS)
CHANGED_PANELS = balanced("point_changes", tuple(CHANGED))
BEETLE_PANELS = balanced("beetle_changes", tuple(BEETLES))
POLLEN_BARRIER_PANELS = balanced("pollen_barriers", POLLEN_BARRIERS)
HYBRID_PANELS = balanced("hybrid_lines", tuple(HYBRIDS))
