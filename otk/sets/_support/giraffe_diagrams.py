"""What the giraffe, gene-pool, gas-exchange, blood-path and gut plates show.

Drawn by ``otk.pictures.giraffe_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Steps of evolution: (what is drawn, could Darwin explain it?).
IDEAS = {"crowd": ("many young are born and few live", True), "reach": ("long necks reach the leaves", True), "kept": ("long necks become common", True), "slip": ("a changed DNA letter makes a new form", False)}
#: A hundred people in balance: (share of the recessive allele in tenths, affected, carriers).
POOLS = {"half": (5, 25, 50), "third": (3, 9, 42), "fifth": (2, 4, 32), "tenth": (1, 1, 18)}
#: Gas exchange: (animal, surface, does blood carry the oxygen?).
BREATHERS = {"earthworm": ("earthworm", "skin", True), "planarian": ("planarian", "skin", False), "fish": ("fish", "gills", True), "insect": ("grasshopper", "air tubes", False)}
#: Paths of blood: (kind, does blood bathe the cells?).
LOOPS = {"open": ("open", True), "single": ("closed, one loop", False), "double": ("closed, two loops", False), "none": ("no blood at all", False)}
#: Guts: (openings, shape).
GUTS = {"tube": (2, "plain tube"), "parts": (2, "tube with separate parts"), "branches": (1, "branched"), "sac": (1, "simple sac")}

IDEA_PANELS = balanced("darwins_giraffes", tuple(IDEAS))
POOL_PANELS = balanced("hundred_people_and_one_gene", tuple(POOLS))
GAS_PANELS = balanced("how_four_animals_take_in_oxygen", tuple(BREATHERS))
LOOP_PANELS = balanced("four_ways_blood_moves", tuple(LOOPS))
GUT_PANELS = balanced("four_simple_guts", tuple(GUTS))
