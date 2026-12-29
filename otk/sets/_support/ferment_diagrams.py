"""What the yeast, working-muscle, fuel-carbon, colchicine and big-molecule plates show.

Drawn by ``otk.pictures.ferment_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

LOOP = {"nad": "goes back to glycolysis", "co2": "gas that leaves", "ethanol": "takes the electrons at the end", "atp": "energy for the cell"}
#: A substance in a working muscle: (found with oxygen, found without oxygen).
FOUND = {"both": (True, True), "with_air": (True, False), "without_air": (False, True), "never": (False, False)}
#: Carbon atoms of a fuel that can end up in acetyl CoA.
FUEL = {"glucose": 4, "eight": 8, "twelve": 12, "sixteen": 16}
#: Cells: (spindle, chromatids in each chromosome, cells).
CELLS = {"lined_up": (True, 2, 1), "scattered": (False, 2, 1), "parting": (True, 1, 1), "two_cells": (False, 1, 2)}
KINDS = {"protein": "amino acids", "fat": "fatty acids and glycerol", "dna": "nucleotides", "starch": "sugars"}

LOOP_PLATES = balanced("yeast_loop", tuple(LOOP))
FOUND_PANELS = balanced("muscle_with_air", tuple(FOUND))
FUEL_PANELS = balanced("fuel_carbons", tuple(FUEL))
COLCHICINE_PANELS = balanced("colchicine_cells", tuple(CELLS))
KIND_PANELS = balanced("big_molecules", tuple(KINDS))


def acetyl(name: str) -> int:
    """Two-carbon pieces a fuel gives."""
    return FUEL[name] // 2
