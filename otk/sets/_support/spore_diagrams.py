"""What the speech-area, brain-section, virus, fungus and body-plan plates show.

Drawn by ``otk.pictures.spore_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

SPEECH = {"front": "plans the movements of speech", "side": "understands heard words", "back": "handles sight", "top": "feels touch"}
MIDLINE = {"hypothalamus": "keeps body heat, thirst and hunger in range", "medulla": "sets the rhythm of breathing", "cerebellum": "keeps balance", "pituitary": "gland that hangs below and releases hormones"}
CELLS = {"bacterium": "cell with DNA but no nucleus", "phage": "DNA in a protein coat with a tail", "flu": "RNA in a coat with a spiky envelope", "yeast": "cell with a nucleus"}
SPORES = {"mould": "zygospore where two hyphae without walls meet", "mushroom": "four spores on a basidium", "cup": "eight spores in an ascus", "chytrid": "spores that swim with a tail"}
#: Animals: (outer cover, limbs, blood).
PLANS = {"crab": ("chitin shell", "jointed legs", "open"), "snail": ("lime shell", "one foot", "open"), "worm": ("thin moist skin", "tiny bristles", "closed"), "star": ("spiny skin", "tube feet", "water canals")}

SPEECH_PLATES = balanced("speech_areas", tuple(SPEECH))
MIDLINE_PLATES = balanced("brain_midline", tuple(MIDLINE))
CELL_PANELS = balanced("cells_and_viruses", tuple(CELLS))
SPORE_PANELS = balanced("spore_makers", tuple(SPORES))
PLAN_PANELS = balanced("four_body_plans", tuple(PLANS))
