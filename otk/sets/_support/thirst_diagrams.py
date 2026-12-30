"""What the water-balance, thyroid-axis, hormone-at-work and back-lobe plates show.

Drawn by ``otk.pictures.thirst_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Dials: (salt in the blood, ADH in the blood, urine made): 0 low, 1 usual, 2 high.
WATER = {"dry": (2, 2, 0), "soaked": (0, 0, 2), "lacking": (2, 0, 2), "flooded": (0, 2, 0)}
#: The thyroid line: (TRH, TSH, thyroxine, size of the thyroid): 0 none or small, 1 usual, 2 high or large.
AXES = {"usual": (1, 1, 1, 1), "no_tsh": (2, 0, 0, 0), "no_trh": (0, 0, 0, 0), "no_iodine": (2, 2, 0, 2)}
#: Hormones at work: (hormone, gland that makes it, what the picture shows).
WORK = {"bone": ("calcitonin", "thyroid", "calcium goes into bone"), "liver": ("insulin", "pancreas", "sugar is stored as glycogen"), "milk": ("prolactin", "front pituitary", "milk is made"), "night": ("melatonin", "pineal", "the body gets ready for sleep")}
#: Organs around the pituitary: (hormone, lobe that lets it out, what it does there).
LOBE = {"kidney": ("ADH", "back", "saves water"), "womb": ("oxytocin", "back", "squeezes the baby out"), "breast": ("oxytocin", "back", "squeezes milk out"), "thyroid": ("TSH", "front", "makes thyroxine")}

WATER_PANELS = balanced("four_water_dials", tuple(WATER))
AXIS_PANELS = balanced("four_thyroid_axes", tuple(AXES))
WORK_PANELS = balanced("four_hormones_at_work", tuple(WORK))
LOBE_PLATES = balanced("organs_around_the_pituitary", tuple(LOBE))
