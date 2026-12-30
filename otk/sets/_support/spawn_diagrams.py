"""What the inner-ear, genome, two-flask and mushroom plates show.

Drawn by ``otk.pictures.spawn_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

EAR = {"ampulla": "feels the head turning", "otolith": "feels the head tilting", "cochlea": "hears sound", "nerve": "carries signals to the brain"}
#: Genomes: (shape, wound on histones, inside a nucleus).
GENOMES = {"bacterium": ("one ring", False, False), "archaeon": ("one ring", True, False), "nucleus": ("several rods", True, True), "phage": ("one rod in a coat", False, False)}
#: Did the flask turn cloudy or its cells burst: (broth alone, broth with living cells).
FLASKS = {"virus": (False, True), "free": (True, True), "dead": (False, False), "eaten": (True, False)}
MUSHROOM = {"cap": "shelters the gills", "gill": "makes the spores", "stalk": "lifts the cap", "threads": "take in food from the soil"}

EAR_PLATES = balanced("inner_ear_parts", tuple(EAR))
GENOME_PANELS = balanced("dna_of_four_kinds", tuple(GENOMES))
FLASK_PANELS = balanced("broth_with_and_without_cells", tuple(FLASKS))
MUSHROOM_PLATES = balanced("mushroom_parts", tuple(MUSHROOM))
