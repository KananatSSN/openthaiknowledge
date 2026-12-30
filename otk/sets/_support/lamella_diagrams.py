"""What the chloroplast, light-flow, leaf-sugar, pore-clock, dyed-flower and water-climb plates show.

Drawn by ``otk.pictures.lamella_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

ADDRESS = {"stack": "stacked sheets where photosystem II sits", "bridge": "single sheets with photosystem I", "fluid": "where carbon dioxide is fixed", "inside": "space where protons gather"}
#: Light reactions: what still comes out (oxygen, ATP, NADPH).
FLOWS = {"whole": (True, True, True), "ring": (False, True, False), "cut": (False, False, False), "leaky": (True, False, True)}
#: Sugars in the leaf: (carbons, phosphates).
LEAF_SUGARS = {"pgal": (3, 1), "rubp": (5, 2), "glucose": (6, 0), "sucrose": (12, 0)}
#: Pores: (open by day, open by night, carbons of the first product).
CLOCKS = {"c3": (True, False, 3), "c4": (True, False, 4), "cam": (False, True, 4), "dry": (False, False, None)}
#: White flowers whose stems stand in coloured water: (petal colours, what the stem stands in).
FLOWERS = {"plain": (("white",), "plain water"), "red": (("red",), "red water"), "split": (("red", "blue"), "red and blue water"), "waxed": (("white",), "red water, stem waxed shut")}
#: Ways water rises: (what drives it, metres it can manage).
CLIMBS = {"leaves": ("water leaving the leaves pulls", 100), "roots": ("the root pushes", 10), "tubes": ("water creeps up a thin tube", 1), "pump": ("air pressure pushes under a pump", 10)}

ADDRESS_PLATES = balanced("chloroplast_address", tuple(ADDRESS))
FLOW_PANELS = balanced("light_flow_blocked", tuple(FLOWS))
SUGAR_PANELS = balanced("sugars_of_the_leaf", tuple(LEAF_SUGARS))
CLOCK_PANELS = balanced("pores_by_day_and_night", tuple(CLOCKS))
DYE_PANELS = balanced("dyed_white_flowers", tuple(FLOWERS))
CLIMB_PANELS = balanced("four_ways_water_climbs", tuple(CLIMBS))
