"""What the embryo-age, sperm, egg-coat, tadpole-layer and chick-sac plates show.

Drawn by ``otk.pictures.zona_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Human young: (day, what it is).
AGES = {"zygote": (1, "one cell"), "morula": (4, "solid ball"), "blastocyst": (6, "hollow ball with an inner mass"), "fetus": (70, "organs in place")}
SPERM = {"cap": "enzymes that open the egg's coat", "nucleus": "tightly packed DNA", "middle": "mitochondria that make ATP", "tail": "microtubules set nine and two"}
COATS = {"zona": "clear coat that sets off the sperm's cap", "polar": "small cell left from meiosis", "space": "gap between coat and egg", "egg": "cytoplasm of the egg"}
#: Tadpole parts: (germ layer, what it becomes).
LAYERS = {"tube": ("ectoderm", "brain and spinal cord"), "rod": ("mesoderm", "rod that stiffens the back"), "gut": ("endoderm", "lining of the gut"), "skin": ("ectoderm", "outer skin")}
SACS = {"amnion": "liquid round the embryo guards it", "allantois": "keeps waste and helps gas exchange", "yolk": "holds food", "chorion": "outermost, trades gases with the shell"}

AGE_PANELS = balanced("human_embryo_ages", tuple(AGES))
SPERM_PLATES = balanced("four_parts_of_a_sperm", tuple(SPERM))
COAT_PLATES = balanced("egg_coats", tuple(COATS))
LAYER_PLATES = balanced("frog_layers", tuple(LAYERS))
SAC_PLATES = balanced("four_chick_sacs", tuple(SACS))
