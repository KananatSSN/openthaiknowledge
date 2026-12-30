"""What the plant-cycle, larva, skin, codon-wheel, copying-enzyme and enzyme-heat plates show.

Drawn by ``otk.pictures.codex_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

CYCLE = {"meiosis": "halves the chromosomes to make spores", "spore": "one n cell grows into a plant by mitosis", "gametes": "an n plant makes egg and sperm by mitosis", "join": "egg and sperm join into a 2n cell"}
#: Young animals: (phylum, mark).
YOUNG = {"trochophore": ("Annelida", "belt of hairs round the middle"), "nauplius": ("Arthropoda", "three pairs of jointed legs, sheds its skin"), "pluteus": ("Echinodermata", "long arms on thin rods"), "planula": ("Cnidaria", "solid oval covered in hairs, no gut")}
SKINS = {"frog": "thin wet skin full of slime glands", "lizard": "dry overlapping horny scales", "bird": "feathers", "mammal": "hairs with oil and sweat glands"}
CODONS = {"start": ("AUG", "Met"), "stop": ("UAA", "Stop"), "single": ("UGG", "Trp"), "four": ("GGU", "Gly")}
#: Copying enzymes: (template, product, needs a primer).
COPIERS = {"rna_maker": ("DNA", "RNA", False), "dna_maker": ("DNA", "DNA", True), "back_copier": ("RNA", "DNA", True), "rna_copier": ("RNA", "RNA", False)}
#: Enzymes: warmth at which each works best, in degrees Celsius.
HEATS = {"polar": 12, "human": 37, "compost": 55, "spring": 72}

CYCLE_PLATES = balanced("plant_life_wheel", tuple(CYCLE))
YOUNG_PANELS = balanced("young_of_four_phyla", tuple(YOUNG))
SKIN_KIND_PANELS = balanced("four_animal_skins", tuple(SKINS))
CODON_PLATES = balanced("codon_wheel", tuple(CODONS))
COPIER_PANELS = balanced("four_copying_enzymes", tuple(COPIERS))
HEAT_PANELS = balanced("best_heat_of_four_enzymes", tuple(HEATS))
