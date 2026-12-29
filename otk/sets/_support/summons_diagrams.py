"""What the hormone-target, gland-trigger, thyroid-test, liver and altitude plates show.

Drawn by ``otk.pictures.summons_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

TARGETS = {"two_makers": "made in two places", "inside": "receptor in the nucleus", "surface": "receptor on the membrane", "deaf": "no matching receptor"}
#: What makes a gland release its hormone.
TRIGGERS = {"hormone": "another hormone", "blood": "a substance in the blood", "nerve": "a nerve", "dark": "darkness seen by the eyes"}
#: Blood levels against normal, 100: (thyroxine, TSH).
TESTS = {"thyroid_weak": (30, 230), "pituitary_weak": (35, 25), "thyroid_wild": (220, 15), "pituitary_wild": (210, 240)}
LIVER = {"glucagon": "breaks glycogen, from the pancreas", "epinephrine": "breaks glycogen, from the adrenal", "insulin": "builds glycogen", "cortisol": "makes glucose from amino acids"}
ORGANS = {"kidney": "sends out erythropoietin", "marrow": "makes red cells", "spleen": "breaks down old red cells", "lungs": "take in oxygen"}


def verdict(name: str) -> tuple[str, str]:
    """Which gland is at fault, and whether the body has too little or too much thyroxine."""
    thyroxine, tsh = TESTS[name]
    return ("thyroid" if (thyroxine < 100) != (tsh < 100) else "pituitary"), ("too little" if thyroxine < 100 else "too much")


TARGET_PANELS = balanced("hormone_targets", tuple(TARGETS))
SETOFF_PANELS = balanced("gland_triggers", tuple(TRIGGERS))
TEST_PANELS = balanced("thyroid_blood_tests", tuple(TESTS))
LIVER_PANELS = balanced("liver_signals", tuple(LIVER))
ORGAN_PANELS = balanced("altitude_organs", tuple(ORGANS))
