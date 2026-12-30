"""What the animal-signal, Mendel's-steps, allele, pea and pea-plant plates show.

Drawn by ``otk.pictures.peapod_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Animal signals: (animal, channel, why it suits).
SIGNALS = {"whale": ("whale", "sound", "goes far through water"), "ants": ("ants", "scent", "stays on the ground as a trail"), "firefly": ("firefly", "light", "is seen in the dark"), "bee": ("honey bee", "dance", "is felt inside the dark hive")}
#: Mendel's steps: what is done.
STEPS = {"pure": "each line pollinates itself until all its young are alike", "cross": "pollen is brushed from one line to the other", "selfing": "the first young are left to pollinate themselves", "tally": "the second young are sorted and counted"}
#: Chromosomes: (what is drawn, alleles).
LOCI = {"mixed": ("one gene on a pair", "different"), "alike": ("one gene on a pair", "same"), "parted": ("one chromosome in each sex cell", "different"), "two": ("two genes on a pair", "different")}
#: Sixteen peas: (yellow round, yellow wrinkled, green round, green wrinkled).
PEAS = {"parents": (8, 0, 0, 8), "first": (16, 0, 0, 0), "second": (9, 3, 3, 1), "test": (4, 4, 4, 4)}
#: Crosses of pea plants, T tall and P purple: (parent, parent, tall purple, tall white, short purple, short white).
CROSSES = {"both": ("TtPp", "TtPp", 9, 3, 3, 1), "pure": ("TTPP", "ttpp", 16, 0, 0, 0), "back": ("TtPp", "ttpp", 4, 4, 4, 4), "half": ("Ttpp", "ttpp", 0, 8, 0, 8)}

SIGNAL_PANELS = balanced("four_signals_between_animals", tuple(SIGNALS))
MENDEL_PANELS = balanced("mendels_four_steps", tuple(STEPS))
LOCUS_PANELS = balanced("alleles_on_their_places", tuple(LOCI))
PEA_PANELS = balanced("sixteen_peas_sorted", tuple(PEAS))
CROSS_PANELS = balanced("sixteen_pea_plants_from_a_cross", tuple(CROSSES))
