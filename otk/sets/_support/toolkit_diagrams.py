"""What the root-squash, tRNA, cut-end, DNA-profile and gene-carrier plates show.

Drawn by ``otk.pictures.toolkit_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Dividing cell of a plant with 2n = 4: (chromatids in a chromosome, DNA molecules in a cell).
SQUASHES = {"metaphase": (2, 8), "anaphase": (1, 8), "anaphase1": (2, 8), "metaphase2": (2, 4)}
#: Amino acid: anticodon, written from its 3' end.
ANTICODONS = {"met": "UAC", "val": "CAU", "trp": "ACC", "phe": "AAA"}
#: Cut: bases left of it on the top strand (5' to 3') and on the bottom strand (3' to 5'); None is uncut.
SITES = {"five_end": ("GAATTC", 1, 5), "blunt": ("CCCGGG", 3, 3), "three_end": ("CTGCAG", 5, 1), "nick": ("GAATTC", 1, None)}
#: DNA profile: lengths found at three places, for each of two samples.
PROFILES = {
    "same": (((9, 6), (14, 12), (20, 17)), ((9, 6), (14, 12), (20, 17))),
    "parent": (((9, 6), (14, 12), (20, 17)), ((9, 7), (13, 12), (20, 18))),
    "stranger": (((9, 6), (14, 12), (20, 17)), ((8, 5), (13, 11), (19, 16))),
    "mixed": (((9, 6), (14, 12), (20, 17)), ((9, 8, 6, 5), (14, 13, 12, 11), (20, 19, 17, 16))),
}
GENE_CARRIERS = ("virus", "plasmid", "crown_gall", "liposome")

SQUASH_PANELS = balanced("squash_cells", tuple(SQUASHES))
ANTICODON_PANELS = balanced("codon_partners", tuple(ANTICODONS))
CUT_PANELS = balanced("cut_ends", tuple(SITES))
PROFILE_PANELS = balanced("profile_gels", tuple(PROFILES))
GENE_CARRIER_PANELS = balanced("gene_carriers", GENE_CARRIERS)
