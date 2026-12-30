"""What the gene-entry, carpel-slice, celery and xylem-arm plates show.

Drawn by ``otk.pictures.shuttle_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

ENTRIES = {"naked": "bare DNA slips in from outside", "virus": "a phage brings DNA in", "bridge": "one cell hands DNA over a bridge", "split": "the cell divides and shares copies"}
#: Ovary slices: (carpels, ovules seen).
SLICES = {"one": (1, 2), "two": (2, 8), "three": (3, 6), "five": (5, 10)}
CELERY = {"skin": "outer layer that guards", "corner": "living cells with walls thick at the corners", "wood": "dead pipes that carry water", "ground": "thin-walled cells that store food"}
#: Arms of wood seen in a slice of root.
ARMS = {"two": 2, "three": 3, "four": 4, "many": 12}

ENTRY_PANELS = balanced("genes_into_bacteria", tuple(ENTRIES))
SLICE_PANELS = balanced("carpels_in_a_slice", tuple(SLICES))
CELERY_PLATES = balanced("celery_stalk_cut", tuple(CELERY))
ARM_PANELS = balanced("arms_of_the_xylem", tuple(ARMS))
