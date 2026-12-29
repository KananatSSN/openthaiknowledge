"""What the skin, collecting-duct, sodium, transcription, codon and DNA-tool plates show.

Drawn by ``otk.pictures.recipe_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Skin: (vessels are wide, sweat comes out).
SKINS = {"hot": (True, True), "cold": (False, False), "no_sweat": (True, False), "cold_sweat": (False, True)}
#: Collecting ducts: (salty depth of the kidney, ADH present).
DUCTS = {"both": (True, True), "no_adh": (True, False), "no_salt": (False, True), "neither": (False, False)}
#: Percent of the filtered sodium taken back.
SODIUM = {"proximal": 65, "loop": 25, "distal": 6, "collecting": 3}
COPYING = {"polymerase": "enzyme that moves along", "rna": "new strand, first end hanging free", "template": "strand that is read", "coding": "strand not read"}
#: Coding strands, 5' to 3'.
STRANDS = {"two": "ATGCCATGAGCTAAC", "three": "ATGGCTCGATAAGGC", "four": "ATGAAACCGTTCTAG", "five": "ATGTGGCACGAAGTC"}
STOPS = ("TAA", "TAG", "TGA")
TOOLS = {"cutter": "cuts both strands at one word", "joiner": "seals two pieces", "copier": "adds letters after a primer", "opener": "parts the two strands"}

SKIN_PANELS = balanced("heat_and_skin", tuple(SKINS))
DUCT_PANELS = balanced("duct_gradients", tuple(DUCTS))
SODIUM_PLATES = balanced("sodium_shares", tuple(SODIUM))
COPYING_PLATES = balanced("copying_dna", tuple(COPYING))
STRAND_PLATES = balanced("coding_strands", tuple(STRANDS))
TOOL_PANELS = balanced("dna_tools", tuple(TOOLS))


def amino_acids(name: str) -> int:
    """Amino acids read from the first letter up to a stop."""
    strand, count = STRANDS[name], 0
    for k in range(0, len(strand) - 2, 3):
        if strand[k:k + 3] in STOPS:
            break
        count += 1
    return count
