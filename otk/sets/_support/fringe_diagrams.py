"""What the prokaryote, mould-like protist and fungus plates show.

Drawn by ``otk.pictures.fringe_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

PROKARYOTES = {"clostridium": "rod with a spore at the end", "mycoplasma": "no wall", "leptospira": "thin tight coil with hooked ends", "archaea": "lives in a boiling spring"}
MOULDS = {"amoeba": "one cell takes in bacteria", "plasmodium": "one great sheet with many nuclei", "stalks": "stalked cases of spores", "water_mould": "threads on a dead fish"}
FUNGI = {"mycorrhiza": "threads around a root", "chytrid": "cases in the skin of a frog", "mushroom": "four spores on a club", "sac": "eight spores in a sac"}

PROKARYOTE_PANELS = balanced("microbe_portraits", tuple(PROKARYOTES))
MOULD_PANELS = balanced("mould_lookalikes", tuple(MOULDS))
FUNGUS_PANELS = balanced("fungus_lives", tuple(FUNGI))
