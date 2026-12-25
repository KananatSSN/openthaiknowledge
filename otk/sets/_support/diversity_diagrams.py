"""What the fossil, microbe, fungus, plant-group and animal-group plates show.

Drawn by ``otk.pictures.diversity_pictures``. A question reads its answer from the
same spec the picture is drawn from.
"""

from __future__ import annotations

from typing import NamedTuple

from .process_diagrams import marked

#: Rock layers from the bottom up: (name, start, end) in millions of years ago.
PERIODS = (("Cambrian", 539, 485), ("Ordovician", 485, 443), ("Silurian", 443, 419),
           ("Devonian", 419, 359), ("Carboniferous", 359, 299), ("Permian", 299, 252),
           ("Triassic", 252, 201), ("Jurassic", 201, 145), ("Cretaceous", 145, 66),
           ("Cenozoic", 66, 0))
MARKED_PERIODS = ("Cambrian", "Devonian", "Triassic", "Cretaceous")
CELL_KINDS = ("cyanobacterium", "bacterium", "alga", "yeast")
PROTIST_WAYS = ("conjugation", "fission", "budding", "schizogony")
FUNGI = ("chytrid", "zygomycete", "ascomycete", "basidiomycete")
SPORE_PLANTS = ("moss", "lycophyte", "horsetail", "fern")
ARTHROPODS = ("centipede", "millipede", "insect", "spider")
TRAITS = ("jaws", "limbs", "amnion", "feathers")


class Tree(NamedTuple):
    """A branching tree as nested pairs of names."""
    asset_id: str
    tree: tuple


ANIMAL_TREE = ("Porifera", ("Cnidaria", ((("Annelida", "Mollusca"), "Arthropoda"),
                                         ("Echinodermata", "Chordata"))))
VERTEBRATE_TREE = ("Lamprey", ("Eel", ("Frog", ("Baboon", ("Snake", ("Crocodile", "Bird"))))))
#: The branch on which each trait arose.
TRAIT_CLADES = {"jaws": VERTEBRATE_TREE[1], "limbs": VERTEBRATE_TREE[1][1],
                "amnion": VERTEBRATE_TREE[1][1][1], "feathers": "Bird"}


def leaves(tree) -> tuple[str, ...]:
    return (tree,) if isinstance(tree, str) else tuple(x for part in tree for x in leaves(part))


ROCK_LAYERS = marked("rock_periods", MARKED_PERIODS)
CELL_PANELS = marked("four_cells", CELL_KINDS)
PROTIST_PANELS = marked("protist_reproduction", PROTIST_WAYS)
FUNGUS_PANELS = marked("fungal_spores", FUNGI)
SPORE_PLANT_PANELS = marked("spore_plants", SPORE_PLANTS)
ARTHROPOD_PANELS = marked("arthropod_groups", ARTHROPODS)
ANIMAL_TREES = (Tree("animal_tree", ANIMAL_TREE),)
TRAIT_TREES = marked("vertebrate_tree", TRAITS)
