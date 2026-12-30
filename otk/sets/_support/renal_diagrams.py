"""What the kidney-sieve, duct-wall, acid-base and salt-saving plates show.

Drawn by ``otk.pictures.renal_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Particles: (radius in nanometres, charge, share of ten that pass).
PARTICLES = {"small": (0.4, 0, 10), "plus": (3.0, 1, 7), "plain": (3.0, 0, 4), "minus": (3.0, -1, 0)}
#: Duct cells: (hormone outside, water channels in the skin of the cell, salty tissue around).
DUCTS = {"thirsty": (True, True, True), "full": (False, False, True), "deaf": (True, False, True), "washed": (True, True, False)}
#: Blood: (carbon dioxide in mmHg, hydrogencarbonate in mmol/L).
BLOODS = {"slow_breath": (60, 24), "acid_made": (40, 12), "fast_breath": (20, 24), "acid_lost": (40, 40)}
CHAIN_ORGANS = {"liver": "keeps sending out the raw protein", "kidney": "sends renin when pressure falls", "adrenal": "sends aldosterone", "vessel": "narrows and lifts the pressure"}

PARTICLE_PANELS = balanced("sieve_in_the_kidney", tuple(PARTICLES))
DUCT_PANELS = balanced("pores_in_the_duct_wall", tuple(DUCTS))
BLOOD_PANELS = balanced("acid_base_scales", tuple(BLOODS))
SALT_PLATES = balanced("salt_saving_chain", tuple(CHAIN_ORGANS))
