"""What the muscle, cilium, swimming-and-crawling and scent-signal plates show.

Drawn by ``otk.pictures.movement_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from .process_diagrams import marked

MUSCLE_PARTS = ("nerve_ending", "t_tubule", "reticulum", "thin_filament")
CILIUM_PARTS = ("dynein_arm", "outer_doublet", "central_pair", "membrane")
MOVERS = ("squid", "earthworm", "jellyfish", "shark")
SCENTS = ("ant_trail", "moth_scent", "queen_bee", "flower_scent")

MUSCLE_PLATES = marked("muscle_signal", MUSCLE_PARTS)
CILIUM_PLATES = marked("cilium_section", CILIUM_PARTS)
MOVER_PANELS = marked("animal_movement", MOVERS)
SCENT_PANELS = marked("scent_signals", SCENTS)
