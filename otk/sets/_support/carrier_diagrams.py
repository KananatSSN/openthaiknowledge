"""What the uptake, leaf-stalk, X-chromosome, hair-and-sight and defender plates show.

Drawn by ``otk.pictures.carrier_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Substance left outside the cells, in percent of the start: (without ATP poison, with it).
UPTAKES = {"helped": (50, 50), "active": (20, 100), "none": (100, 100), "both": (20, 60)}
#: Leaf stalks in centimetres: 30 with no big allele, 5 more for each one.
STALKS = {"zero": 30, "three": 45, "five": 55, "six": 60}
#: Sons: (has the fragile X allele, has the ALD allele).
SONS = {"healthy": (False, False), "fragile": (True, False), "ald": (False, True), "together": (True, True)}
#: People: (hair alleles, sex chromosomes with the sight allele on each X).
PEOPLE = {"bald_man": ("12", "+Y"), "blind_man": ("22", "cY"), "bald_woman": ("11", "++"), "carrier_woman": ("12", "+c")}
DEFENDERS = {"helper": "signals to a B cell", "killer": "makes a sick cell burst", "eater": "swallows and shows pieces of the germ", "maker": "pours out antibodies"}

UPTAKE_PANELS = balanced("uptake_with_poison", tuple(UPTAKES))
STALK_PANELS = balanced("leaf_stalk_lengths", tuple(STALKS))
SON_PANELS = balanced("sons_with_two_genes", tuple(SONS))
PEOPLE_PANELS = balanced("hair_and_sight_genes", tuple(PEOPLE))
DEFENDER_PANELS = balanced("four_defenders", tuple(DEFENDERS))
