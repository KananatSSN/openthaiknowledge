"""What the ovary-place, flower-share, mango and embryo-store plates show.

Drawn by ``otk.pictures.orchard_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Flower: (where the ovary sits, number of pistils).
OVARIES = {"below": ("under the petals", 1), "above": ("over the petals", 1), "cup": ("inside a loose cup", 5), "lotus": ("sunk in a flat-topped block", 9)}
#: Plants of one kind: which flowers grow on plant one and on plant two (m male, f female, b both).
SHARES = {"apart": ("mmm", "fff"), "together": ("mmf", "mmf"), "perfect": ("bbb", "bbb"), "mixed": ("bbm", "bbm")}
MANGO = {"skin": "outer layer of the fruit wall", "flesh": "middle layer of the fruit wall", "stone": "inner layer of the fruit wall", "coat": "grew from the skin of the ovule"}
#: The embryo's food: (store, chromosome sets in the store).
STORES = {"pine": ("female gametophyte", 1), "grain": ("endosperm", 3), "bean": ("seed leaves", 2), "fern": ("green heart-shaped plant", 1)}

OVARY_PANELS = balanced("ovary_above_or_below", tuple(OVARIES))
SHARE_PANELS = balanced("who_has_which_flowers", tuple(SHARES))
MANGO_PLATES = balanced("mango_cut_open", tuple(MANGO))
STORE_PANELS = balanced("stores_for_the_embryo", tuple(STORES))
