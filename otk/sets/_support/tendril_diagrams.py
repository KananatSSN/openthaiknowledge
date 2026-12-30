"""What the antibody-curve, plant-movement, auxin, plant-stress and neuron plates show.

Drawn by ``otk.pictures.tendril_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Places on the antibody curve: (day, level); the same germ comes on days 0 and 40.
CURVE = {"wait": (4, 2), "first": (14, 22), "between": (36, 6), "second": (48, 90)}
MOVES = {"tube": "grows toward a chemical", "tendril": "coils round what it touches", "root": "grows toward water", "mimosa": "folds the same way wherever it is touched"}
#: Shoots: auxin on the (left, right) side; light comes from the right except for the second.
SHOOTS = {"side": (14, 4), "top": (9, 9), "capped": (8, 8), "cut": (0, 0)}
STRESSES = {"drought": "pores shut", "flood": "air spaces form in the root", "salt": "solutes gather in root cells", "cold": "membrane lipids with more bends"}
NEURON = {"dendrite": "takes signals in", "body": "makes proteins, with Nissl bodies", "axon": "carries the impulse, wrapped in myelin", "ending": "releases the transmitter"}

CURVE_PLATES = balanced("response_curve_points", tuple(CURVE))
MOVE_PANELS = balanced("plant_moves", tuple(MOVES))
SHOOT_PANELS = balanced("auxin_in_four_shoots", tuple(SHOOTS))
STRESS_PANELS = balanced("stress_answers", tuple(STRESSES))
NEURON_PLATES = balanced("neuron_parts", tuple(NEURON))
