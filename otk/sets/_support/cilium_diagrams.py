"""What the airway-cell, cell-event, proton, pollen-mother-cell and DNA-line plates show.

Drawn by ``otk.pictures.cilium_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

AIRWAY = {"cilium": "waving hair built on microtubules", "stub": "still finger propped up by actin", "seal": "belt that joins neighbours so nothing leaks between them", "power": "makes ATP for the beating"}
EVENTS = {"swallow": ("cell membrane", "takes a bag in"), "bud": ("golgi body", "sends off a bag of digesting enzymes"), "copy": ("nucleus", "writes RNA from DNA"), "release": ("cell membrane", "empties a bag of protein outside")}
#: Mitochondria: (pH between the membranes, pH of the matrix, is the ATP-making channel open?).
PILES = {"uphill": (5, 7, True), "level": (7, 7, True), "reversed": (7, 5, True), "plugged": (5, 7, False)}
#: Pollen-making cells: (cells side by side, what the chromosomes do).
POLLEN = {"pairs": (1, "pairs lined up"), "apart": (1, "pairs pulled apart"), "second": (2, "single chromosomes lined up"), "four": (4, "resting nuclei")}
#: Points on the line of DNA in one cell: (amount, what the cell is doing).
LINE = {"young": (2, "growing"), "copying": (3, "copying its DNA"), "parting": (4, "chromatids move to the poles"), "daughter": (2, "just split from its sister")}

AIRWAY_PLATES = balanced("airway_cells_cut_open", tuple(AIRWAY))
EVENT_PANELS = balanced("four_events_in_a_cell", tuple(EVENTS))
PILE_PANELS = balanced("four_proton_piles", tuple(PILES))
POLLEN_PANELS = balanced("cells_that_make_pollen", tuple(POLLEN))
LINE_PLATES = balanced("dna_line_through_mitosis", tuple(LINE))
