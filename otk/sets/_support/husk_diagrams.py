"""What the sleeping-seed, bract, embryo-sac, fruit and anther plates show.

Drawn by ``otk.pictures.husk_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

WAKERS = {"fire": "heat cracks a hard coat", "water": "water washes out an inhibitor", "bird": "a gut wears the coat thin", "mangrove": "grows on the parent with no rest"}
SHOWY = {"bougainvillea": "three coloured bracts around small flowers", "anthurium": "one bract beside a spike of tiny flowers", "banana": "bracts folded over rows of flowers", "eggplant": "petals with no bract"}
#: Embryo sac stages: (nuclei, cells).
STAGES = {"one": (1, 1), "two": (2, 1), "four": (4, 1), "ripe": (8, 7)}
#: Fruits: (flowers, ovaries in each flower, seeds in each small fruit).
FRUITS = {"lotus": (1, 20, 1), "pineapple": (100, 1, 0), "pea": (1, 1, 6), "mango": (1, 1, 1)}
ANTHER = {"mother": "cells that divide by meiosis", "tapetum": "layer that feeds the pollen", "bundle": "veins that bring food", "skin": "outer covering"}

WAKER_PANELS = balanced("seed_wakers", tuple(WAKERS))
SHOWY_PANELS = balanced("bracts_or_petals", tuple(SHOWY))
STAGE_PANELS = balanced("sac_growth_stages", tuple(STAGES))
FRUIT_PANELS = balanced("four_fruit_kinds", tuple(FRUITS))
ANTHER_PLATES = balanced("anther_cut", tuple(ANTHER))
