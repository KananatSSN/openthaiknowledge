"""What the plant movement, hormone, structure and reproduction plates show.

Drawn by ``otk.pictures.plant_pictures``. A question reads its answer from the
same spec the picture is drawn from.
"""

from __future__ import annotations

from typing import NamedTuple

from .process_diagrams import marked

MOVEMENTS = ("shoot", "root", "tendril", "mimosa")
HORMONE_ROUTES = ("auxin", "cytokinin", "ethylene", "abscisic_acid")
LIFE_STEPS = ("meiosis", "growth", "gametes", "fertilisation")
WOOD_LAYERS = ("phloem", "cambium", "sapwood", "heartwood")
SECTIONS = ("dicot_root", "monocot_root", "dicot_stem", "monocot_stem")
EMBRYO_SAC = ("egg", "synergid", "polar", "antipodal")
FRUIT_PARTS = ("pericarp", "seed_coat", "endosperm", "embryo")


class StomaChange(NamedTuple):
    """A pair of guard cells before and after; ``change`` is "opens" or "closes"."""
    asset_id: str
    change: str

    def widths(self) -> tuple[int, int]:
        """The pore before and after, in micrometres."""
        return (0, 8) if self.change == "opens" else (8, 0)


MOVEMENT_PANELS = marked("plant_movements", MOVEMENTS)
HORMONE_MAPS = marked("hormone_routes", HORMONE_ROUTES)
STOMA_CHANGES = tuple(StomaChange(f"stoma_{c}", c) for c in ("opens", "closes"))
LIFE_CYCLES = marked("flowering_life_cycle", LIFE_STEPS)
WOOD_SECTIONS = marked("wood_section", WOOD_LAYERS)
SECTION_PANELS = marked("plant_sections", SECTIONS)
EMBRYO_SACS = marked("embryo_sac", EMBRYO_SAC)
FRUIT_SECTIONS = marked("fruit_section", FRUIT_PARTS)
