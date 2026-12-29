"""What the reabsorption, thirst, tubule-ion, replication-fork and translation plates show.

Drawn by ``otk.pictures.tubule_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Stretches of a nephron each substance is taken back in.
TAKEN_BACK = {"glucose": ("proximal",), "bicarbonate": ("proximal", "ascending", "distal", "collecting"), "water": ("proximal", "descending", "collecting"), "urea": ("proximal", "collecting")}
THIRST = ("sensor", "release", "duct", "drink")
#: Tubule cells: (ion sent into the urine, ion sent into the blood).
ION_TRAFFIC = {"acid_day": ("H⁺", "HCO₃⁻"), "ammonium": ("NH₄⁺", "HCO₃⁻"), "alkaline_day": ("HCO₃⁻", "H⁺"), "failed": (None, None)}
FORK = ("helicase", "primer", "polymerase", "ligase")
MESSAGE = ("template", "codon", "anticodon", "ribosome")

TAKEN_BACK_PANELS = balanced("reabsorption_maps", tuple(TAKEN_BACK))
THIRST_PLATES = balanced("thirst_loop", THIRST)
ION_PANELS = balanced("tubule_ions", tuple(ION_TRAFFIC))
FORK_PLATES = balanced("fork_workers", FORK)
MESSAGE_PLATES = balanced("message_to_protein", MESSAGE)
