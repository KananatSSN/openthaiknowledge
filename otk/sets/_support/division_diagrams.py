"""What the block-cell, tissue-mass, division-stage, crossing-over and gamete plates show.

Drawn by ``otk.pictures.division_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from typing import NamedTuple

from .molecule_diagrams import balanced

#: Cells of eight unit cubes: (width, depth, height) of a piece, and how many pieces.
BLOCKS = {"cube": ((2, 2, 2), 1), "slab": ((4, 2, 1), 1), "rod": ((8, 1, 1), 1), "separate": ((1, 1, 1), 8)}
DIVISION_STAGES = ("metaphase", "anaphase", "anaphase1", "anaphase2")
EXCHANGES = ("non_sisters", "sisters", "other_pair", "no_exchange")
#: Sex chromosomes carried by (egg, sperm).
GAMETES = {"egg_two_x": ("XX", "Y"), "sperm_xy": ("X", "XY"), "sperm_two_y": ("X", "YY"), "sperm_none": ("X", "")}


class MassLines(NamedTuple):
    """Change in mass (%) of tissues A and B after a day at 0, 2, ... 20 % sucrose."""
    asset_id: str
    a: tuple[int, ...]
    b: tuple[int, ...]


BLOCK_PANELS = balanced("block_cells", tuple(BLOCKS))
STAGE_PANELS = balanced("division_counts", DIVISION_STAGES)
EXCHANGE_PANELS = balanced("crossing_over", EXCHANGES)
GAMETE_PANELS = balanced("sex_gametes", tuple(GAMETES))

_NEAR = {4: (6, 3, 0, -4, -8, -12, -15, -18, -20, -22, -24), 2: (4, 0, -5, -9, -13, -17, -20, -23, -26, -29, -31),
         6: (12, 8, 4, 0, -4, -9, -13, -16, -19, -21, -23)}
_FAR = {10: (18, 15, 12, 8, 4, 0, -4, -8, -11, -14, -16), 12: (20, 17, 14, 11, 8, 4, 0, -4, -7, -10, -12),
        14: (22, 19, 16, 13, 10, 7, 4, 0, -3, -6, -8)}
#: Each pair of balance points, with either tissue the more concentrated one.
MASS_GRAPHS = tuple(MassLines(f"tissue_mass_{x}_{y}_{'ab' if first else 'ba'}",
                              *((_FAR[y], _NEAR[x]) if first else (_NEAR[x], _FAR[y])))
                    for x, y in ((4, 10), (2, 12), (6, 14), (4, 14)) for first in (True, False))
