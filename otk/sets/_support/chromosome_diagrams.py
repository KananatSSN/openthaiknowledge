"""What the faulty-meiosis, gene-position, faulty-anaphase, gene-map, DNA-amount and fork plates show.

Drawn by ``otk.pictures.chromosome_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Copies of the (long, middle, short) chromosome in the four gametes of a cell with 2n = 6.
MEIOSES = {
    "no_fault": ((1, 1, 1), (1, 1, 1), (1, 1, 1), (1, 1, 1)),
    "first_one_pair": ((1, 2, 1), (1, 2, 1), (1, 0, 1), (1, 0, 1)),
    "second_one_pair": ((1, 2, 1), (1, 0, 1), (1, 1, 1), (1, 1, 1)),
    "first_two_pairs": ((1, 2, 2), (1, 2, 2), (1, 0, 0), (1, 0, 0)),
}
#: Genes of an AaBb plant: the chromosomes, each a list of (allele, place from 0 at the top to 1).
GENE_PLACES = {
    "different_pairs": ((("A", 0.3),), (("a", 0.3),), (("B", 0.3),), (("b", 0.3),)),
    "close_ab": ((("A", 0.62), ("B", 0.76)), (("a", 0.62), ("b", 0.76))),
    "close_mixed": ((("A", 0.62), ("b", 0.76)), (("a", 0.62), ("B", 0.76))),
    "far_apart": ((("A", 0.08), ("B", 0.92)), (("a", 0.08), ("b", 0.92))),
}
ANAPHASES = ("normal", "no_centromere", "two_centromeres", "sisters_stuck")
GENE_PARTS = ("promoter", "start_codon", "coding", "stop_codon")
#: Stage: (chromosomes in the drawn cell, chromatids in each), for a species with 2n = 4.
SPERM_STAGES = {"dividing": (8, 1), "primary": (4, 2), "secondary": (2, 2), "sperm": (2, 1)}
FORK_FAULTS = ("complete", "no_ligase", "no_primase", "no_helicase")

MEIOSIS_PANELS = balanced("meiosis_faults", tuple(MEIOSES))
PLACE_PANELS = balanced("linked_genes", tuple(GENE_PLACES))
ANAPHASE_PANELS = balanced("anaphase_faults", ANAPHASES)
GENE_PLATES = balanced("gene_map", GENE_PARTS)
DNA_PLATES = balanced("dna_amounts", tuple(SPERM_STAGES))
FORK_PANELS = balanced("fork_faults", FORK_FAULTS)
