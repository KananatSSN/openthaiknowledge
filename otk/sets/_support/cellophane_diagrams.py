"""What the cellophane-bag, root-hair, X-gene, bar-chart, hair and family-square plates show.

Drawn by ``otk.pictures.cellophane_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Where things are after an hour: (starch inside, starch outside, amino acid inside, amino acid outside).
BAGS = {"sorted": (True, False, True, True), "torn": (True, True, True, True), "sealed": (True, False, True, False), "swapped": (False, True, True, True)}
#: Size of the vacuole, in % of a full one: (root-hair cell, the cell beside it).
HAIRS = {"watered": (100, 100), "first": (52, 100), "later": (30, 62), "last": (16, 16)}
#: Sex chromosomes and the recessive allele "a" or the dominant "A" each X carries.
SEXES = {"son_shows": ("a", None), "carrier": ("A", "a"), "daughter_shows": ("a", "a"), "son_clear": ("A", None)}
#: How many of 160 young fall in each class of the trait.
CHARTS = {"smooth": (1, 10, 27, 42, 42, 27, 10, 1), "dominant": (120, 40), "blend": (40, 80, 40), "letters": (58, 34, 14, 54)}
#: (sex, bald?): baldness needs one B in a man and two in a woman.
HEADS = {"bald_woman": ("woman", True), "hairy_man": ("man", False), "bald_man": ("man", True), "hairy_woman": ("woman", False)}
#: Couples: (mother's two X, father's X); "b" is the allele for colour blindness.
COUPLES = {"quarter": ("Bb", "B"), "sons": ("bb", "B"), "none": ("BB", "b"), "either": ("Bb", "b")}

BAG_PANELS = balanced("bag_after_an_hour", tuple(BAGS))
HAIR_PANELS = balanced("root_hair_in_four_soils", tuple(HAIRS))
SEX_PANELS = balanced("one_gene_on_the_x", tuple(SEXES))
CHART_PANELS = balanced("classes_of_a_trait", tuple(CHARTS))
HEAD_PANELS = balanced("four_heads_of_hair", tuple(HEADS))
COUPLE_PANELS = balanced("four_sight_couples", tuple(COUPLES))
