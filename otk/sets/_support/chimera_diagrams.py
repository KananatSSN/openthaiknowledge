"""What the filter-pressure, ion, urine, mixed-virus and yeast-message plates show.

Drawn by ``otk.pictures.chimera_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Glomeruli: (blood pushes out, liquid in the capsule pushes back, blood proteins pull back), in mmHg.
FILTERS = {"usual": (55, 15, 30), "blocked": (55, 25, 30), "bled": (48, 15, 30), "thin": (55, 15, 20)}
#: Dissolved substances: (charge, millimoles per litre inside a cell, outside it).
IONS = {"potassium": ("+", 140, 4), "sodium": ("+", 12, 145), "chloride": ("−", 8, 110), "protein": ("−", 60, 2)}
#: People: (ADH in the blood as dots, urine in millilitres an hour).
WATERS = {"thirsty": (9, 25), "usual": (5, 60), "drank": (1, 250), "deaf": (9, 220)}
#: Viruses: (type of DNA, type of coat).
PHAGES = {"pure_a": ("A", "A"), "a_in_b": ("A", "B"), "b_in_a": ("B", "A"), "pure_b": ("B", "B")}
MESSAGES = {"copy": "RNA is copied from DNA", "splice": "introns are cut out", "load": "one kind of amino acid is loaded on a tRNA", "read": "a ribosome reads the mRNA"}

FILTER_PANELS = balanced("through_the_filter", tuple(FILTERS))
ION_PANELS = balanced("salts_in_and_out", tuple(IONS))
WATER_PANELS = balanced("water_and_urine", tuple(WATERS))
PHAGE_PANELS = balanced("mixed_phage", tuple(PHAGES))
MESSAGE_PANELS = balanced("yeast_message", tuple(MESSAGES))
