"""What the dividing-cell, seedling-organelle, paired-chromosome, bond and transport plates show.

Drawn by ``otk.pictures.onset_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

DIVIDING = ("plant_anaphase", "animal_anaphase", "plate", "furrow")
ORGANELLES = ("glyoxysome", "etioplast", "chloroplast", "mitochondrion")
#: Cells: (homologues joined in pairs, separate structures, chromatids in each).
CHROMOSOMES = {"pachytene": (True, 3, 4), "mitosis": (False, 6, 2), "second_division": (False, 3, 2), "gamete": (False, 3, 1)}
BONDS = ("ester", "hydrogen", "disulfide", "hydrophobic")
#: Substances: (through a protein, against the gradient, energy spent).
ROUTES = {"potassium": (True, True, True), "vitamin_a": (False, False, False), "chloride": (True, False, False), "sucrose": (True, True, False)}

DIVIDING_PANELS = balanced("division_cells", DIVIDING)
ORGANELLE_PANELS = balanced("seedling_organelles", ORGANELLES)
CHROMOSOME_PANELS = balanced("paired_chromosomes", tuple(CHROMOSOMES))
BOND_PANELS = balanced("fold_bonds", BONDS)
ROUTE_PANELS = balanced("membrane_routes", tuple(ROUTES))
