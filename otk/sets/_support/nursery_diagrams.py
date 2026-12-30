"""What the sperm, dyed-tadpole, lifetime, hormone, follicle, early-stage and egg plates show.

Drawn by ``otk.pictures.nursery_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Sperm at the egg's coat: (has a cap, has mitochondria, has a tail).
SWIMMERS = {"whole": (True, True, True), "capless": (False, True, True), "powerless": (True, False, True), "tailless": (True, True, False)}
#: Layer dyed in the young embryo and where the dye turns up.
DYES = {"inner": ("endoderm", "gut and liver"), "outer": ("ectoderm", "skin and nerve cord"), "middle": ("mesoderm", "heart and muscle blocks"), "rod": ("mesoderm", "notochord")}
LIFETIMES = {"girl_early": "egg mother cells multiply before birth", "girl_birth": "primary oocytes wait in the first division", "boy_birth": "spermatogonia rest", "man": "primary spermatocytes form without end"}
#: Men's blood: (LH, testosterone), where 5 is usual.
MEN = {"usual": (5, 5), "taking": (1, 9), "testis": (9, 1), "gland": (1, 1)}
SIGNALS = {"grow": "FSH makes the follicle grow", "burst": "LH bursts the follicle", "build": "oestrogen rebuilds the lining", "hold": "progesterone keeps the lining thick"}
EARLY = {"zygote": (1, "one cell"), "morula": (2, "solid ball of cells"), "blastula": (3, "hollow ball"), "gastrula": (4, "layers with an opening")}
#: Cells of an animal with 2n = 4: (chromosomes, each doubled, polar bodies).
EGGS = {"second": (2, True, 1), "first": (4, True, 0), "done": (2, False, 2), "joined": (4, False, 2)}

SWIMMER_PANELS = balanced("sperm_meet_the_coat", tuple(SWIMMERS))
PAINT_PANELS = balanced("dyed_layer_tadpoles", tuple(DYES))
LIFETIME_PLATES = balanced("egg_and_sperm_lifetimes", tuple(LIFETIMES))
MEN_PANELS = balanced("four_men_two_hormones", tuple(MEN))
STRIP_PLATES = balanced("follicle_over_lining", tuple(SIGNALS))
EARLY_PANELS = balanced("cut_open_early_stages", tuple(EARLY))
WAITING_PANELS = balanced("egg_waiting_in_the_tube", tuple(EGGS))
