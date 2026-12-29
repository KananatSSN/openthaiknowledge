"""What the secondary-tissue, leaf-cell, stem-section, year-ring and conducting-cell plates show.

Drawn by ``otk.pictures.wood_pictures``. A question reads its answer from the same spec
the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

SECONDARY_TISSUES = ("cork", "phelloderm", "phloem", "xylem")
LEAF_CELLS = ("bundle_sheath", "guard", "hair", "subsidiary")
STEMS = ("scattered", "ring", "woody", "hollow")
#: Width of each year's ring in the wood strip, oldest first (relative units).
RING_WIDTHS = (170, 176, 82, 160, 262, 168)
RING_MARKS = ("early_wood", "late_wood", "dry_year", "wet_year")
CONDUCTING_CELLS = ("vessel_member", "tracheid", "parenchyma", "sieve_tube")

SECONDARY_PLATES = balanced("secondary_tissues", SECONDARY_TISSUES)
LEAF_CELL_PLATES = balanced("leaf_cells", LEAF_CELLS)
STEM_PANELS = balanced("stem_kinds", STEMS)
RING_PLATES = balanced("year_rings", RING_MARKS)
CELL_PANELS = balanced("conducting_cells", CONDUCTING_CELLS)
