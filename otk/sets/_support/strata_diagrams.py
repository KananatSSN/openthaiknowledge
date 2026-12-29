"""What the root core, stem strip, leaf slice and pipe plates show.

Drawn by ``otk.pictures.strata_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

ROOT = {"endodermis": "last ring of the cortex", "pericycle": "first ring of the stele", "xylem": "star that carries water", "phloem": "lies between the arms"}
STEM = {"pith": "soft middle", "cambium": "thin dividing layer", "phloem": "has companion cells", "cork": "outer dead cover"}
LEAF = {"palisade": "tall green cells in a row", "spongy": "loose cells with air", "vein": "thick walls that stain red", "guard": "green pair in the skin"}
PIPES = {"bubble": "gas blocks a water pipe", "detour": "water leaves by the side pits", "sieve": "sugar flows beside a companion cell", "plug": "a plate sealed after a wound"}

ROOT_PLATES = balanced("root_core", tuple(ROOT))
STEM_PLATES = balanced("stem_strip", tuple(STEM))
SLICE_PLATES = balanced("leaf_slice", tuple(LEAF))
PIPE_PANELS = balanced("pipe_troubles", tuple(PIPES))
