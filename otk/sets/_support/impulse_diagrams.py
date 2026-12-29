"""What the synapse, nerve-layout, single-cell, moving-body and insect-leg plates show.

Drawn by ``otk.pictures.impulse_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Synapses: (transmitter in the gap, enzyme working, receptors free).
SYNAPSES = {"usual": (6, True, True), "enzyme_blocked": (20, False, True), "no_release": (0, True, True), "receptor_blocked": (6, True, False)}
LAYOUTS = ("hydra", "flatworm", "shrimp", "squid")
SINGLE_CELLS = ("amoeba", "euglena", "paramecium", "diatom")
MOVERS = ("jellyfish", "earthworm", "starfish", "dragonfly")
#: Muscles of a jumping leg that are contracted: (extensor, flexor).
LEGS = {"straight": (True, False), "bent": (False, True), "locked": (True, True), "slack": (False, False)}

SYNAPSE_PANELS = balanced("synapse_states", tuple(SYNAPSES))
LAYOUT_PANELS = balanced("nerve_layouts", LAYOUTS)
SINGLE_CELL_PANELS = balanced("protist_motion", SINGLE_CELLS)
MOVER_PANELS = balanced("moving_bodies", MOVERS)
LEG_PANELS = balanced("leg_muscles", tuple(LEGS))
