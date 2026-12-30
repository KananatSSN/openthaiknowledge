"""What the DNA-strip, chromosome-set, gullet, arm and earthworm plates show.

Drawn by ``otk.pictures.crawler_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

PARENT = "ATGCCATTGACG"
#: The same stretch of DNA in each young plant (a dash marks a lost letter).
YOUNG = {"clone": "ATGCCATTGACG", "slip": "ATGCCGTTGACG", "gamma": "ATG----TGACG", "added": "ATGCCCAGATTGACG"}
#: Chromosome sets in a leaf cell: (from species 1, from species 2).
SETS = {"plain": (2, 0), "three": (3, 0), "same": (4, 0), "joined": (2, 2)}
GULLET = {"behind": "ring muscle squeezes behind the food", "ahead": "ring muscle rests ahead of the food", "gate": "valve that lets food into the stomach", "store": "bag that churns food with acid"}
#: Arm poses: (upper-arm muscle that shortens, forearm muscles that shorten).
POSES = {"reach": ("triceps", "extensors"), "curl": ("biceps", "flexors"), "stop": ("biceps", "extensors"), "punch": ("triceps", "flexors")}
WORM = {"thin": "ring muscles shorten and long muscles rest", "thick": "long muscles shorten and ring muscles rest", "bristle": "grips the soil", "fluid": "body fluid that keeps its volume"}

YOUNG_DNA_PANELS = balanced("parent_and_young_strips", tuple(YOUNG))
SET_PANELS = balanced("chromosome_sets_in_four_plants", tuple(SETS))
GULLET_PLATES = balanced("food_down_the_gullet", tuple(GULLET))
POSE_PANELS = balanced("four_arm_poses", tuple(POSES))
WORM_PLATES = balanced("worm_on_the_move", tuple(WORM))
