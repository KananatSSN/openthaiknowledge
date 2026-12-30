"""What the milk-reflex, balloon-arm, tissue, high-sugar and nephron plates show.

Drawn by ``otk.pictures.letdown_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Steps between sucking and milk: (what carries the message, what happens).
MILK = {"nerve": ("nerve signal", "from the skin to the brain"), "axon": ("oxytocin", "down nerve ends into the back lobe"), "blood": ("oxytocin", "through the blood to the breast"), "squeeze": ("muscle", "squeezes milk into the duct")}
#: Balloon arms: (biceps short?, triceps short?, elbow bent?).
ARMS = {"bend": (True, False, True), "straight": (False, True, False), "false_bend": (False, True, True), "false_straight": (True, False, False)}
#: Tissues: (nuclei in a cell, stripes?, branched?, does it shorten?).
TISSUES = {"skeletal": ("many", True, False, True), "smooth": ("one", False, False, True), "heart": ("one", True, True, True), "tendon": ("one", False, False, False)}
#: Places hurt by high blood sugar, and what happens there.
SUGAR = {"brain": "feels thirst", "vessel": "wall hardens and pressure rises", "kidney": "sugar holds water back so more urine forms", "pancreas": "holds the cells that make insulin"}
NEPHRON = {"collecting": "lets water out when ADH arrives", "thick": "pumps salt out but holds its water", "first": "takes back all the glucose", "knot": "filters the blood"}

MILK_PLATES = balanced("milk_on_request", tuple(MILK))
ARM_PANELS = balanced("balloon_arm_models", tuple(ARMS))
TISSUE_PANELS = balanced("three_muscles_and_a_tendon", tuple(TISSUES))
SUGAR_PLATES = balanced("where_high_sugar_hurts", tuple(SUGAR))
NEPHRON_PLATES = balanced("nephron_with_its_vessels", tuple(NEPHRON))
