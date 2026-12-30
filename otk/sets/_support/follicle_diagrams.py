"""What the monthly hormone, helped fertilization, ovary, placenta and hen's egg plates show.

Drawn by ``otk.pictures.follicle_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Hormones over the month: (made by, highest level, day of the highest level).
MONTH = {"lh": ("pituitary", 95, 14), "fsh": ("pituitary", 38, 14), "oestrogen": ("ovary", 60, 13), "progesterone": ("ovary", 66, 21)}
#: Helped fertilization: (what goes in, where, must the sperm swim to the egg?).
HELP = {"icsi": ("one sperm", "into the egg itself", False), "ai": ("sperm", "into the womb", True), "gift": ("eggs and sperm", "into the egg tube", True), "zift": ("zygote", "into the egg tube", True)}
#: Ovaries: (ripe follicles, yellow bodies).
OVARIES = {"many_ripe": (5, 0), "one_ripe": (1, 0), "many_yellow": (0, 5), "one_yellow": (0, 1)}
PLACENTA = {"villi": "fingers of chorion where waste crosses", "cord": "blood pipes between embryo and chorion", "pool": "mother's blood that takes the waste away", "bag": "water round the embryo"}
EGG = {"amnion": "bag of water that cushions and keeps the embryo wet", "chorion": "outermost skin under the shell, trades gases", "yolk_sac": "holds the food", "allantois": "stores the waste"}

MONTH_PLATES = balanced("four_hormones_of_the_month", tuple(MONTH))
HELP_PANELS = balanced("where_sperm_meets_egg_with_help", tuple(HELP))
OVARY_PANELS = balanced("ovaries_of_big_and_small_litters", tuple(OVARIES))
PLACENTA_PLATES = balanced("across_the_placenta", tuple(PLACENTA))
EGG_PLATES = balanced("inside_a_hen_egg_with_embryo", tuple(EGG))
