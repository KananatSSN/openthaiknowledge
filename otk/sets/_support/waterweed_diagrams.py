"""What the light-colour, leaf-exchange, field, bubble and plant-pipe plates show.

Drawn by ``otk.pictures.waterweed_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Lamps of equal strength: (wavelength in nm, share of the light the leaf takes in, bubbles a minute).
LAMPS = {"red": (660, 85, 30), "green": (530, 20, 7), "blue": (450, 90, 24), "far_red": (740, 3, 0)}
#: Arrows at a leaf in the sun: (which way, what it is).
TRADE = {"gas_in": ("in", "carbon dioxide"), "gas_out": ("out", "oxygen"), "up": ("in", "water"), "down": ("out", "sugar")}
#: Fields: (water in the soil, light on the leaf, has working leaves?).
FIELDS = {"drip": ("wet", "strong", True), "drought": ("dry", "strong", True), "cool": ("dry", "strong", False), "shade": ("wet", "weak", True)}
#: Jars of waterweed: (lamp distance in cm or None for no light, has hydrogencarbonate?, bubbles a minute).
JARS = {"near": (10, True, 40), "far": (40, True, 8), "dark": (None, True, 0), "plain": (10, False, 5)}
#: Cells of the pipes: (alive when working?, what it carries or does).
PIPES = {"vessel": (False, "carries water"), "sieve": (True, "carries sugar"), "companion": (True, "feeds the sugar pipe"), "fibre": (False, "props the stem")}

LAMP_PANELS = balanced("one_leaf_under_four_lamps", tuple(LAMPS))
TRADE_PLATES = balanced("what_a_leaf_takes_and_gives", tuple(TRADE))
FIELD_PANELS = balanced("which_plant_works_hardest", tuple(FIELDS))
JAR_PANELS = balanced("counting_waterweed_bubbles", tuple(JARS))
PIPE_PLATES = balanced("living_and_dead_pipe_cells", tuple(PIPES))
