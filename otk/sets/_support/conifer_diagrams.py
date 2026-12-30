"""What the plant-sign, plant-key, animal-tree, twig and stem-and-root plates show.

Drawn by ``otk.pictures.conifer_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Plants: (has pipes?, what carries the seeds or spores).
PLANTS = {"cone": (True, "naked seeds on cone scales"), "frond": (True, "spore dots under the leaf"), "fruit": (True, "seeds inside a fruit"), "moss": (False, "spore case on a stalk")}
#: Ends of the key: answers to (pipes?, pipes in root and leaf too?, seeds?, cones?).
KEY = {"moss": (False, False, False, False), "whisk": (True, False, False, False), "pine": (True, True, True, True), "bloom": (True, True, True, False)}
#: Branches of the animal tree: (layers of cells in the embryo, first opening becomes, sheds its skin?).
TREE = {"star": (3, "anus", False), "beetle": (3, "mouth", True), "snail": (3, "mouth", False), "jelly": (2, "mouth", False)}
#: A twig cut lengthways: what each part makes.
TWIG = {"tip": "makes the twig longer", "cambium": "makes wood inwards and food pipes outwards", "wood": "dead pipes that carry water", "cork_maker": "makes cork for the bark"}
#: Slices: (organ, seed leaves, how the pipes lie).
ORGANS = {"ring": ("stem", 2, "bundles in one ring"), "scatter": ("stem", 1, "bundles scattered"), "star": ("root", 2, "star in the middle"), "circle": ("root", 1, "many pipes round a pith")}

PLANT_PANELS = balanced("four_plant_signs", tuple(PLANTS))
KEY_PLATES = balanced("walk_through_the_key", tuple(KEY))
TREE_PLATES = balanced("animal_tree_with_numbers", tuple(TREE))
TWIG_PLATES = balanced("twig_cut_lengthways", tuple(TWIG))
ORGAN_PANELS = balanced("stems_and_roots_cut_across", tuple(ORGANS))
