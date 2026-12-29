"""What the underground-organ, shoot-tip, cell-wall, potometer and seedling plates show.

Drawn by ``otk.pictures.sprout_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

STORES = ("potato", "ginger", "taro", "sweet_potato")
TIP_PARTS = ("apical", "protoderm", "procambium", "ground")
WALLS = ("collenchyma", "sclereid", "vessel", "sieve_tube")
POTOMETERS = ("still_air", "fan", "bagged", "no_leaves")
SEEDLINGS = ("side_light", "tip_cut", "tip_capped", "top_light")

STORE_PANELS = balanced("underground_stores", STORES)
TIP_PLATES = balanced("shoot_tip_parts", TIP_PARTS)
WALL_PANELS = balanced("four_cell_walls", WALLS)
POTOMETER_PANELS = balanced("potometers", POTOMETERS)
SEEDLING_PANELS = balanced("seedling_light", SEEDLINGS)
