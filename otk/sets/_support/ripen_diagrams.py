"""What the immunity, broken-night, growth-direction, cytokinin and ripening plates show.

Drawn by ``otk.pictures.ripen_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

GUARDS = {"many_kinds": "each cell fits one antigen", "memory": "second answer is faster and higher", "engulf": "a macrophage eats anything", "barrier": "skin keeps germs out"}
#: One day each: spells of (hours, light).
NIGHTS = {"long_night": ((8, True), (16, False)), "short_night": ((15, True), (9, False)),
          "broken": ((8, True), (7.5, False), (0.5, True), (8, False)), "nap": ((6, True), (2, False), (7, True), (9, False))}
CRITICAL_NIGHT = 12
TURNS = {"to_light": "stem bends to the lamp", "down": "root bends down, many starch grains", "to_water": "root bends to moist soil, few starch grains", "trap": "hairs inside the lobes shut a leaf"}
#: Leaves: (heated patch, cytokinin in the patch after 4 h, yellow after 12 weeks).
LEAVES = {"gene_hot": (True, 90, False), "gene_cool": (False, 16, False), "plain_hot": (True, 4, True), "plain_cool": (False, 2, True)}
#: Fruits: day on which respiration peaks; None when it never rises.
PEAKS = {"natural": 9, "never": None, "delayed": 15, "gassed": 4}

GUARD_PANELS = balanced("guard_kinds", tuple(GUARDS))
NIGHT_PANELS = balanced("night_breaks", tuple(NIGHTS))
TURN_PANELS = balanced("growing_toward", tuple(TURNS))
LEAF_PANELS = balanced("cytokinin_leaves", tuple(LEAVES))
PEAK_PANELS = balanced("ripening_curves", tuple(PEAKS))


def longest_dark(name: str) -> float:
    """Hours of the longest unbroken dark spell."""
    return max(hours for hours, light in NIGHTS[name] if not light)
