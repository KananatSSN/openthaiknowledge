"""What the notochord, leaf-trap, salmon and pea-bench plates show.

Drawn by ``otk.pictures.trapline_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Chordates: (where the stiff rod lies, kept by the grown animal).
RODS = {"lancelet": ("from nose to tail", True), "squirt": ("only in the tail of the larva", False), "lamprey": ("along the back with small arches", True), "human": ("shrunk to the cores of the discs", True)}
TRAPS = {"pitcher": "slippery jar of digesting juice", "snap": "two lobes that shut", "sticky": "hairs with drops of glue", "bladder": "bag under water that sucks"}
JOURNEY = {"hatch": "young fish learn the smell of the stream", "leave": "silver young swim down to the sea", "feed": "they grow for years in the ocean", "return": "grown fish follow the smell home"}
BENCH = {"cut": "anthers cut from the mother flower", "dust": "pollen brought from the other pure line", "self": "F1 flower bagged to pollinate itself", "count": "F2 plants counted, three to one"}

ROD_PANELS = balanced("where_the_rod_lies", tuple(RODS))
TRAP_PANELS = balanced("four_leaf_traps", tuple(TRAPS))
SALMON_PLATES = balanced("salmon_round_trip", tuple(JOURNEY))
BENCH_PLATES = balanced("mendel_pea_bench", tuple(BENCH))
