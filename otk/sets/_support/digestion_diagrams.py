"""What the gut, intestine, gastrin, pancreas and protein-enzyme plates show.

Drawn by ``otk.pictures.digestion_pictures``. A question reads its answer from the same spec
the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Animal: (gut length in body lengths, caecum size 0 to 3, stomach chambers).
GUTS = {"carnivore": (4, 0, 1), "omnivore": (8, 1, 1), "hindgut": (12, 3, 1), "ruminant": (25, 2, 4)}
INTESTINE_PLACES = ("duodenum", "jejunum", "ileum_end", "colon")
#: Patient: (gastrin, stomach acid, pepsin), healthy people = 100.
GASTRIN_CASES = {"healthy": (100, 100, 100), "no_g_cells": (0, 30, 35), "tumour": (240, 230, 220), "acid_blocker": (210, 25, 40)}
#: What was put into the duodenum: (HCO3- in the juice, enzymes in the juice), per cent of the tube.
DUODENUM_TESTS = {"acid": (85, 20), "fat_and_peptides": (20, 85), "both": (85, 85), "salt_water": (20, 20)}
PROTEASES = ("enterokinase", "trypsin", "chymotrypsin", "carboxypeptidase")

GUT_PANELS = balanced("animal_guts", tuple(GUTS))
INTESTINE_PLATES = balanced("intestine_places", INTESTINE_PLACES)
GASTRIN_PANELS = balanced("gastrin_cases", tuple(GASTRIN_CASES))
JUICE_PANELS = balanced("pancreatic_juice", tuple(DUODENUM_TESTS))
PROTEASE_PLATES = balanced("protease_cascade", PROTEASES)
