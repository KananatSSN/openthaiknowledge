"""What the egg, sperm, tadpole, helped-conception, embryo, germ-layer and DNA-count plates show.

Drawn by ``otk.pictures.hatch_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Egg cells: (polar bodies, sperm inside).
EGGS = {"first": (0, False), "released": (1, False), "entered": (1, True), "zygote": (2, True)}
SPERM = {"cap": "sac of enzymes from the Golgi body", "head": "tightly packed DNA", "middle": "rings of mitochondria", "tail": "microtubules that beat"}
#: Frogs: (thyroxine level, urea in the waste), 0 to 4.
FROGS = {"tadpole": (1, 0), "legs": (4, 2), "adult": (2, 4), "no_gland": (0, 0)}
HELP = {"insemination": "sperm put into the womb", "dish": "egg and sperm mixed in a dish", "needle": "one sperm put into the egg", "transfer": "embryo put into the womb"}
#: Embryos: layers of cells around the inside, 0 for a solid ball.
EMBRYOS = {"morula": 0, "blastula": 1, "two_layers": 2, "three_layers": 3}
LAYERS = {"skin": "ectoderm", "tube": "neural tube", "middle": "mesoderm", "gut": "endoderm"}
#: Cells of a testis sample: heights of the peaks at one, two and four DNA sets.
COUNTS = {"normal": (9, 2, 1.2), "blocked_duct": (7, 6, 3), "no_halving": (0, 8, 4.5), "body_only": (0, 9, 0)}

EGG_PANELS = balanced("egg_stages", tuple(EGGS))
SPERM_PLATES = balanced("sperm_parts", tuple(SPERM))
FROG_PANELS = balanced("thyroxine_frogs", tuple(FROGS))
HELP_PANELS = balanced("ways_to_conceive", tuple(HELP))
EMBRYO_PANELS = balanced("early_embryos", tuple(EMBRYOS))
GERM_PLATES = balanced("germ_layers_slice", tuple(LAYERS))
COUNT_PANELS = balanced("dna_histograms", tuple(COUNTS))
