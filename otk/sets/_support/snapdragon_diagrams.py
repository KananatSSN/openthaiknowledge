"""What the sex-cell, gene-square, flower-count, limb-pair and beetle-change plates show.

Drawn by ``otk.pictures.snapdragon_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Pea plants: (genotype, number of kinds of sex cell).
GAMETES = {"two": ("TtPPRRYY", 2), "four": ("TtPpRRYY", 4), "eight": ("TtPpRrYY", 8), "sixteen": ("TtPpRrYy", 16)}
#: One-gene crosses: (parent, parent, kinds of genotype, kinds of look).
SQUARES = {"aa": ("Aa", "AA", 2, 1), "bb": ("BB", "bb", 1, 1), "cc": ("Cc", "Cc", 3, 2), "ff": ("Ff", "ff", 2, 2)}
#: Sixteen young flowers: (looks with their numbers, how the trait passes on).
FLOWERS = {"blend": ((("red", 4), ("pink", 8), ("white", 4)), "incomplete dominance"), "both": ((("red and white", 16),), "codominance"), "helpers": ((("purple", 9), ("white", 7)), "two genes needed together"), "blocker": ((("white", 13), ("blue", 3)), "one gene hides another")}
#: Pairs of body parts: (same origin?, same job?).
LIMBS = {"arm_fin": (True, False), "wings": (False, True), "hands": (True, True), "wing_leg": (False, False)}
#: Beetles before and after: (cause, does the colour decide who is left?).
CHANGES = {"disaster": ("few live through a landslide", False), "arrivals": ("newcomers walk in", False), "eaten": ("birds see and eat one colour", True), "mates": ("beetles pair with their own colour", True)}

GAMETE_PANELS = balanced("kinds_of_sex_cell", tuple(GAMETES))
SQUARE_PANELS = balanced("four_squares_of_one_gene", tuple(SQUARES))
PETAL_PANELS = balanced("sixteen_flowers_from_a_cross", tuple(FLOWERS))
LIMB_PANELS = balanced("limbs_with_and_without_shared_bones", tuple(LIMBS))
DRIFT_PANELS = balanced("beetles_before_and_after", tuple(CHANGES))
