"""What the adaptation, rock-layer, muscle, nerve and exercise plates show.

Drawn by ``otk.pictures.sinew_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Changes: (what changed, passed on to the young).
CHANGES = {"moth": ("hidden by its colours", True), "germs": ("lives beside the medicine", True), "finch": ("beak shaped for its food", True), "arm": ("grown big by training", False)}
#: Rock layers, counted from the bottom: (place from the bottom, what lies in it).
ROCKS = {"trilobite": (1, "sea animal with a jointed shell"), "fish": (2, "first animals with a backbone"), "dinosaur": (3, "large land reptile"), "mammoth": (4, "large hairy mammal")}
MUSCLE = {"fibre": "one long muscle cell", "bundle": "many cells wrapped together", "tendon": "tough cord from muscle to bone", "bone": "hard part that is pulled"}
#: What a nerve drives: (nervous system, striped, will).
NERVES = {"arm": ("somatic", True, True), "heart": ("autonomic", True, False), "gut": ("autonomic", False, False), "gland": ("autonomic", None, False)}
#: Two hours: (blood sugar, glucagon), each up, down or level.
HOURS = {"run": ("down", "up"), "meal": ("up", "down"), "shot": ("up", "up"), "rest": ("level", "level")}

CHANGE_PANELS = balanced("adapted_or_not", tuple(CHANGES))
ROCK_PLATES = balanced("rock_layers", tuple(ROCKS))
MUSCLE_PLATES = balanced("muscle_tendon_bone", tuple(MUSCLE))
MOVER_PANELS = balanced("what_each_nerve_moves", tuple(NERVES))
HOUR_PANELS = balanced("sugar_and_glucagon", tuple(HOURS))
