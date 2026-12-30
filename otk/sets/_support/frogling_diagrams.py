"""What the hormone-entry, steroid-cell, pituitary-target, gut and tadpole plates show.

Drawn by ``otk.pictures.frogling_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Messengers: (how it reaches the cell's answer, needs a carrier or a receptor in the skin).
ENTRY = {"steroid": ("slips through the membrane to a receptor inside", False), "peptide": ("binds a receptor on the skin that makes a second message", True), "carried": ("is let in by a carrier", True), "gate": ("opens a channel for ions", True)}
CELL = {"smooth": "tubes without dots that build steroids", "rough": "flat sacs with dots that build proteins to send out", "power": "folded bean that makes ATP", "drop": "round store of fat"}
#: Hormones of the front pituitary by where they act.
TARGETS = {"prolactin": "milk gland", "tsh": "thyroid", "acth": "adrenal cortex", "growth": "long bone"}
#: Parts of the gut: what each sends into the blood or the gut.
GUT = {"stomach": "sends sour food on", "duodenum": "sends secretin when sour food comes", "pancreas": "sends out bicarbonate when told", "gallbladder": "squeezes out bile"}
#: Tadpoles after eight weeks: (own thyroid, thyroxine added, what they become).
TADPOLES = {"normal": (True, False, "frog of normal size"), "removed": (False, False, "large tadpole"), "early": (True, True, "tiny frog"), "rescued": (False, True, "frog of normal size")}

ENTRY_PANELS = balanced("how_hormones_enter", tuple(ENTRY))
STEROID_PLATES = balanced("steroid_making_cell", tuple(CELL))
TARGET_PANELS = balanced("front_pituitary_targets", tuple(TARGETS))
ACID_PLATES = balanced("gut_hormone_triggers", tuple(GUT))
TADPOLE_PANELS = balanced("tadpoles_and_thyroid", tuple(TADPOLES))
