"""What the bird-lung, unborn-child, body-fluid, Rh and stomach-lining plates show.

Drawn by ``otk.pictures.plasma_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Parts for breathing: (whose, does gas pass into the blood here?, what it is).
AIRWAYS = {"bird_sac": ("bird", False, "air sac, stores and moves air"), "bird_lung": ("bird", True, "lung of fine tubes with one-way air"), "windpipe": ("human", False, "windpipe, carries air"), "alveolus": ("human", True, "tiny sacs at the ends of the tubes")}
#: Organs before birth: (organ, makes red cells?, note).
MAKERS = {"liver": ("liver", True, "chief maker in the middle months"), "spleen": ("spleen", True, "helps for a few months"), "marrow": ("bone marrow", True, "takes over and goes on for life"), "kidney": ("kidney", False, "makes urine")}
#: Fluids: (protein in grams per litre, rounded; red cells?).
FLUIDS = {"plasma": (70, False), "lymph": (30, False), "blood": (70, True), "filtrate": (0, False)}
#: Mother and child: (mother's Rh, child's Rh, pregnancy, does antibody attack the child?).
RHESUS = {"first": ("-", "+", 1, False), "second": ("-", "+", 2, True), "reverse": ("+", "-", 2, False), "match": ("-", "-", 2, False)}
#: Stomach lining: (mucus, acid, cause).
LININGS = {"healthy": ("thick", "usual", "no drug"), "steroid": ("thin", "usual", "steroid drug"), "gastrin": ("thick", "more", "too much gastrin"), "blocker": ("thick", "less", "acid-blocking drug")}

SAC_PLATES = balanced("bird_and_human_breathing", tuple(AIRWAYS))
MAKER_PLATES = balanced("unborn_child_and_its_organs", tuple(MAKERS))
FLUID_PANELS = balanced("four_fluids_of_the_body", tuple(FLUIDS))
RH_PANELS = balanced("mother_and_unborn_child_blood", tuple(RHESUS))
MUCUS_PANELS = balanced("stomach_lining_in_four_people", tuple(LININGS))
