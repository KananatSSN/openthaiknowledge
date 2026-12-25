"""Q51: which organism is matched to the period it first appears in? Mammals, in the
Triassic (ข). Arthropods and jawless fishes go back to the Cambrian, and undisputed
fossils of flowering plants begin in the Cretaceous, not the Jurassic.

The generator numbers four rock layers and asks where a group's oldest fossils lie."""

from otk.sets._support.diversity_diagrams import PERIODS

FIRST = {"trilobites": "Cambrian", "jawless_fishes": "Cambrian", "tetrapods": "Devonian",
         "forests": "Devonian", "mammals": "Triassic", "dinosaurs": "Triassic",
         "flowering_plants": "Cretaceous"}
# Approximate age of the oldest accepted fossils, millions of years.
AGE = {"trilobites": 521, "jawless_fishes": 518, "tetrapods": 375, "forests": 385, "mammals": 225,
       "dinosaurs": 233, "flowering_plants": 130}


def solve(group="mammals", parts=("Cambrian", "Devonian", "Triassic", "Cretaceous")):
    return parts.index(FIRST[group]) + 1


def check(group="mammals", parts=("Cambrian", "Devonian", "Triassic", "Cretaceous")):
    """Date the fossil and see which layer holds that age."""
    layer = [name for name, start, end in PERIODS if start >= AGE[group] > end]
    return parts.index(layer[0]) + 1


PARAMS = {"group": "mammals", "parts": ("Cambrian", "Devonian", "Triassic", "Cretaceous")}
VARIANTS = [{"group": g, "parts": ("Triassic", "Cretaceous", "Cambrian", "Devonian")}
            for g in FIRST if g != "mammals"]
ANSWER = solve(**PARAMS)
