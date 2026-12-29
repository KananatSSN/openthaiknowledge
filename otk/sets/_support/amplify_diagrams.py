"""What the PCR, crossing-over, electron, light-balance, spectrum and carbon plates show.

Drawn by ``otk.pictures.amplify_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Stages of the test: degrees Celsius.
STAGES = {"rna_copy": 50, "part": 95, "primer": 58, "extend": 72}
#: Cells: (nucleus present, homologous pairs swapping pieces, living).
CELLS = {"meiosis": (True, True, True), "mitosis": (True, False, True), "sieve": (False, False, True), "vessel": (False, False, False)}
ELECTRONS = {"water": "gives electrons", "first": "photosystem beside the water splitter", "second": "photosystem that lights them again", "nadp": "takes them last"}
#: One week of light: (sugar made, sugar burnt), same units.
BALANCES = {"even": (4, 4), "gain": (8, 4), "loss": (2, 4), "dark": (0, 4)}
#: Wavelengths of light, nanometres.
COLOURS = {"blue": 450, "green": 540, "red": 660, "far_red": 730}
#: Leaves: (cells that share the work, taken in at night).
LEAVES = {"rice": (1, False), "maize": (2, False), "pineapple": (1, True), "waste": (0, False)}

STAGE_PLATES = balanced("pcr_temperatures", tuple(STAGES))
CELL_PANELS = balanced("crossing_where", tuple(CELLS))
ELECTRON_PLATES = balanced("electron_path", tuple(ELECTRONS))
BALANCE_PANELS = balanced("light_balance", tuple(BALANCES))
COLOUR_PLATES = balanced("light_spectrum", tuple(COLOURS))
CATCH_PANELS = balanced("carbon_catchers", tuple(LEAVES))
