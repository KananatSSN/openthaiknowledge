"""What the blood-flow, heart-volume, vertebrate-circuit and lymph plates show.

Drawn by ``otk.pictures.circuit_pictures``. A question reads its answer from the same spec
the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

FLOWS = ("healthy_artery", "fatty_artery", "narrow_valve", "capillary")
#: Left ventricle: (fullest volume mL, emptiest volume mL, beats a minute).
HEART_VOLUMES = {"rest": (120, 50, 60), "exercise": (140, 30, 160), "failing": (190, 150, 80), "blood_loss": (70, 40, 120)}
#: Animal: (atria, ventricles, is the wall between the ventricles complete?).
CIRCUITS = {"fish": (1, 1, False), "frog": (2, 1, False), "lizard": (2, 2, False), "bird": (2, 2, True)}
LYMPH_PARTS = ("blood_capillary", "lymph_capillary", "lymph_node", "vein")

FLOW_PANELS = balanced("blood_flows", FLOWS)
VOLUME_PANELS = balanced("heart_volumes", tuple(HEART_VOLUMES))
CIRCUIT_PANELS = balanced("vertebrate_circuits", tuple(CIRCUITS))
LYMPH_PLATES = balanced("lymph_route", LYMPH_PARTS)
