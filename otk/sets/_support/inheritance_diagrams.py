"""What the pollen, gene-place, allele, dominance and blood-group plates show.

Drawn by ``otk.pictures.inheritance_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from .process_diagrams import marked

#: Genotypes of the plants whose pollen mother cells are drawn, one gene on each pair.
POLLEN_PLANTS = {"three_mixed": "AaBbCc", "two_mixed": "AaBBCc", "one_mixed": "AABbcc", "none_mixed": "AAbbCC"}

GENE_PLACES = ("nucleus", "mitochondrion", "chloroplast", "bacterium")

#: Four beetles in each population; a beetle is its pair of alleles at each gene.
POPULATIONS = {"three_alleles": (("12",), ("23",), ("13",), ("11",)),
               "two_alleles": (("12",), ("22",), ("11",), ("12",)),
               "three_genes": (("Aa", "Bb", "Cc"), ("AA", "Bb", "cc"), ("aa", "Bb", "Cc"), ("aa", "bb", "Cc")),
               "one_allele": (("11",), ("11",), ("11",), ("11",))}

#: What the hybrid of a red and a white parent looks like.
HYBRIDS = {"red_hides_white": "red", "blended": "pink", "both_seen": "red and white", "white_hides_red": "white"}

#: Genotype of the person each red cell comes from.
BLOOD_GROUPS = {"group_a": "AO", "group_b": "BO", "group_ab": "AB", "group_o": "OO"}


def antigens(group: str) -> str:
    """The antigens on the red cell: every allele but O makes its own."""
    return "".join(sorted(set(BLOOD_GROUPS[group]) - {"O"}))


POLLEN_PANELS = marked("pollen_mother_cells", tuple(POLLEN_PLANTS))
GENE_PLACE_PLATES = marked("gene_places", GENE_PLACES)
ALLELE_PANELS = marked("beetle_alleles", tuple(POPULATIONS))
DOMINANCE_PANELS = marked("flower_dominance", tuple(HYBRIDS))
BLOOD_PANELS = marked("blood_groups", tuple(BLOOD_GROUPS))
