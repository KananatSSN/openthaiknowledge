"""What the ovary, pregnancy-hormone, sperm-making and sex-hormone plates show.

Drawn by ``otk.pictures.reproduction_pictures``. A question reads its answer from the same
spec the picture is drawn from. The hormone curves are rounded shapes, not measurements.
"""

from __future__ import annotations

import math

from .process_diagrams import marked

OVARY_PARTS = ("follicle", "oocyte", "luteum", "albicans")
PREGNANCY_HORMONES = ("hcg", "luteal", "placental", "fsh")
SPERM_LINE = ("spermatogonium", "primary", "secondary", "spermatid")
GONAD_PARTS = ("leydig", "spermatocyte", "granulosa", "oocyte")

#: Chromosomes in each cell: (name, chromatids).
SPERM_CELLS = {
    "primary": (("autosome", 2), ("autosome", 2), ("X", 2), ("Y", 2)),
    "secondary_x": (("autosome", 2), ("X", 2)),
    "spermatid_x": (("autosome", 1), ("X", 1)),
    "spermatid_y": (("autosome", 1), ("Y", 1)),
}


def hormone_level(name: str, week: float) -> float:
    """Relative level in the blood, by weeks since the last period."""
    if name == "hcg":
        wide = 2.2 if week < 10 else 3.6
        return 0.9 * math.exp(-0.5 * ((week - 10) / wide) ** 2) + 0.13 / (1 + math.exp(-(week - 12)))
    if name == "luteal":                    # progesterone from the corpus luteum
        return 0.42 / (1 + math.exp(-(week - 3) / 0.35)) * (0.12 + 0.88 / (1 + math.exp((week - 10) / 1.4)))
    if name == "placental":                 # progesterone from the placenta
        return 0.95 * (1 - math.exp(-(max(week - 6, 0) / 16) ** 1.3))
    return 0.02 + 0.14 / (1 + math.exp((week - 3) / 0.5))


OVARY_PLATES = marked("ovary_parts", OVARY_PARTS)
HORMONE_GRAPHS = marked("pregnancy_hormones", PREGNANCY_HORMONES)
TUBULE_PLATES = marked("sperm_line", SPERM_LINE)
GONAD_PLATES = marked("gonad_hormones", GONAD_PARTS)
SPERM_CELL_PANELS = marked("sperm_chromosomes", tuple(SPERM_CELLS))
