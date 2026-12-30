"""What the nerve-chain, axon-race, cleared-gap, cord-cut, sense-path and dark-sight plates show.

Drawn by ``otk.pictures.axon_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: From the cord outwards: (length of the first nerve cell, length of the second, what it works on).
CHAINS = {"fight": ("short", "long", "organ"), "rest": ("long", "short", "organ"), "will": ("whole way", None, "skeletal muscle"), "gland": ("whole way", None, "gland that empties into blood")}
#: Axons: (width in micrometres, wrapped in myelin).
AXONS = {"thin_bare": (1, False), "thick_bare": (16, False), "thin_wrapped": (2, True), "thick_wrapped": (8, True)}
#: How the messenger leaves the gap between two nerve cells.
GAPS = {"cut": "an enzyme cuts it up", "back": "the sender takes it back", "glia": "a helper cell takes it in", "stuck": "it stays and keeps acting"}
#: Cuts near the spinal cord: (feeling from that patch, moving of that muscle).
CORD_CUTS = {"back": (False, True), "front": (True, False), "mixed": (False, False), "whole": (True, True)}
#: Senses: the sense organ and the stops on to the cortex.
SENSES = {"taste": ("tongue", "medulla", "thalamus", "cortex"), "smell": ("nose", "bulb", "cortex"), "sight": ("eye", "thalamus", "cortex"), "hearing": ("ear", "medulla", "thalamus", "cortex")}
#: Seeing in the dark: (cones work, minutes until the rods take over, None if they never do).
DARK = {"normal": (True, 8), "no_rods": (True, None), "no_cones": (False, 0), "slow_rods": (True, 20)}

CHAIN_ROUTE_PANELS = balanced("four_ways_out_of_the_cord", tuple(CHAINS))
AXON_PANELS = balanced("four_axons_race", tuple(AXONS))
GAP_PANELS = balanced("clearing_the_gap", tuple(GAPS))
CORD_PANELS = balanced("four_cuts_near_the_cord", tuple(CORD_CUTS))
SENSE_PANELS = balanced("four_sense_paths", tuple(SENSES))
DARK_PANELS = balanced("seeing_in_the_dark_curves", tuple(DARK))
