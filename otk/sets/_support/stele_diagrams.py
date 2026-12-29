"""What the mutant-gene, stem, leaf-and-bark, meristem and conducting-cell plates show.

Drawn by ``otk.pictures.stele_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

ORIGINAL = "AUGGCUCAAUACUGG"
#: Messages from changed copies of one gene, with the place of the change.
MUTANTS = {"silent": ("AUGGCCCAAUACUGG", 5), "swapped": ("AUGGCUGAAUACUGG", 6), "cut_short": ("AUGGCUCAAUAAUGG", 11), "shifted": ("AUGGUCAAUACUGG", 4)}
CODE = {"AUG": "Met", "GCU": "Ala", "GCC": "Ala", "CAA": "Gln", "GAA": "Glu", "UAC": "Tyr", "UGG": "Trp", "GUC": "Val", "AAU": "Asn", "ACU": "Thr", "UAA": "stop"}
STEM = ("xylem", "phloem", "epidermis", "collenchyma")
LEAF_AND_BARK = ("phelloderm", "epidermis", "parenchyma", "collenchyma")
#: Cells: (tissue they grow from, where).
ORIGINS = {"guard_cells": ("protoderm", "leaf"), "root_hair": ("protoderm", "root"), "pericycle": ("procambium", "root"), "cork": ("cork cambium", "bark")}
#: Conducting cells when mature: (nucleus, living, thick second wall, open ends).
CONDUCTORS = {"vessel": (False, False, True, True), "tracheid": (False, False, True, False), "sieve_tube": (False, True, False, True), "companion": (True, True, False, False)}


def peptide(message: str) -> tuple[str, ...]:
    """Amino acids a message gives, up to a stop."""
    chain = []
    for k in range(0, len(message) - 2, 3):
        word = CODE[message[k:k + 3]]
        if word == "stop":
            break
        chain.append(word)
    return tuple(chain)


MUTANT_PANELS = balanced("mutant_products", tuple(MUTANTS))
STEM_PLATES = balanced("stem_tissues", STEM)
LEAF_AND_BARK_PLATES = balanced("leaf_and_bark", LEAF_AND_BARK)
ORIGIN_PANELS = balanced("meristem_products", tuple(ORIGINS))
CONDUCTOR_PANELS = balanced("pipeline_cells", tuple(CONDUCTORS))
