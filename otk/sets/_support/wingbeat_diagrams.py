"""What the isolation, chance, sarcomere, cell-movement and wing plates show.

Drawn by ``otk.pictures.wingbeat_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

ISOLATION = {"habitat": "live in different places", "behaviour": "different mating signals", "structure": "bodies do not fit", "breakdown": "second generation is weak"}
EVENTS = {"founder": "a few leave and start a new group", "bottleneck": "a disaster leaves a few", "selection": "birds take the ones that show", "flow": "members move both ways"}
#: Sarcomere lengths in micrometres; myosin and actin keep theirs.
MYOSIN, ACTIN = 1.6, 1.0
LENGTHS = {"pulled": 3.8, "partial": 2.8, "meeting": 2.0, "short": 1.7}
MOVERS = {"cilia": "microtubules in many short hairs", "flagellum": "microtubules in one long whip", "amoeba": "actin pushes the cell forward", "spindle": "microtubules pull chromosomes"}
#: Wings: (muscles joined to the wing itself, the stroke).
STROKES = {"bee_down": (False, "down"), "bee_up": (False, "up"), "dragonfly_down": (True, "down"), "dragonfly_up": (True, "up")}

ISOLATION_PANELS = balanced("apart_by_what", tuple(ISOLATION))
EVENT_PANELS = balanced("chance_or_choice", tuple(EVENTS))
LENGTH_PANELS = balanced("sarcomere_lengths", tuple(LENGTHS))
MOVER_PANELS = balanced("moving_by_what", tuple(MOVERS))
STROKE_PANELS = balanced("bee_wing_strokes", tuple(STROKES))
