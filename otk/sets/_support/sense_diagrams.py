"""What the insect-nerve, retina, vertebrate-tree, reflex and inner-ear plates show.

Drawn by ``otk.pictures.sense_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

INSECT_NERVES = ("brain", "nerve_cord", "ganglion", "leg_nerve")
RETINA_CELLS = ("rod", "cone", "bipolar", "pigment_cell")
#: Tips of the tree, top to bottom: (name, traits gained on the way there from the root).
TREE = (("lamprey", ()), ("shark", ("jaws",)), ("ray_finned_fish", ("jaws", "bone")), ("frog", ("jaws", "bone", "limbs")),
        ("mammal", ("jaws", "bone", "limbs", "amnion", "hair")), ("crocodile", ("jaws", "bone", "limbs", "amnion")),
        ("bird", ("jaws", "bone", "limbs", "amnion", "feathers")))
TREE_ANIMALS = ("shark", "frog", "crocodile", "mammal")
REFLEX_PARTS = ("sensory", "relay", "motor", "effector")
EAR_CELLS = ("hair_cell", "tectorial", "basilar", "nerve")

INSECT_PLATES = balanced("insect_nerves", INSECT_NERVES)
RETINA_PLATES = balanced("retina_cells", RETINA_CELLS)
TREE_PLATES = balanced("animal_branches", TREE_ANIMALS)
REFLEX_PLATES = balanced("reflex_arc", REFLEX_PARTS)
HEARING_PLATES = balanced("hearing_cells", EAR_CELLS)
