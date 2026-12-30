"""What the food-tissue, plant-flow, water-potential, sperm-gel and cycle-signal plates show.

Drawn by ``otk.pictures.sieve_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Cells of the food-carrying tissue: (alive when ripe, thick second wall, what it does).
BAST = {"sieve": (True, False, "carries sugar"), "companion": (True, False, "loads and feeds its neighbour"), "fibre": (False, True, "gives strength"), "store": (True, False, "stores food")}
#: Flows: (pipe, direction, what drives it).
FLOWS = {"pull": ("xylem", "up", "water leaving the leaf"), "push": ("xylem", "up", "salts gathered in the root at night"), "summer": ("phloem", "down", "sugar made in the leaf"), "spring": ("phloem", "up", "sugar stored in the root")}
#: Water: (solute potential, pressure potential), in megapascals.
WATERS = {"pure": (0.0, 0.0), "firm": (-0.8, 0.6), "limp": (-0.8, 0.0), "syrup": (-2.0, 0.0)}
#: Testis cells: (copies of allele A, copies of allele a).
LANES = {"primary": (2, 2), "body": (1, 1), "secondary": (2, 0), "sperm": (0, 1)}
SIGNALS = {"hcg": "the embryo keeps the yellow body alive", "fsh": "the pituitary makes a follicle grow", "estrogen": "the follicle makes the womb lining grow", "lh": "a surge from the pituitary frees the egg"}

BAST_PLATES = balanced("food_pipe_tissue", tuple(BAST))
FLOW_PANELS = balanced("up_and_down_pipes", tuple(FLOWS))
PSI_PANELS = balanced("water_potential_steps", tuple(WATERS))
LANE_PANELS = balanced("sperm_gel_lanes", tuple(LANES))
SIGNAL_PANELS = balanced("four_cycle_signals", tuple(SIGNALS))
