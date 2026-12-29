"""What the ovary, island-herd and pea-seed plates show.

Drawn by ``otk.pictures.ledger_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

OVARY = {"small": "waiting follicle", "ripe": "large follicle with an egg", "yellow": "makes progesterone", "scar": "white scar left behind"}
#: Herds: (counted at the start, born in the year, died in the year).
HERDS = {"slow": (500, 10, 5), "fast": (200, 10, 4), "steady": (1000, 8, 8), "falling": (400, 4, 12)}
#: Crosses: parents and offspring as (yellow, round) seeds.
PEAS = {"like_one": (((1, 1), (0, 0)), ((1, 1),) * 6), "like_neither": (((1, 0), (0, 1)), ((1, 1),) * 6),
        "mixed": (((1, 1), (1, 1)), ((1, 1), (1, 1), (1, 0), (0, 1), (1, 1), (0, 0))), "all_alike": (((0, 0), (0, 0)), ((0, 0),) * 6)}

OVARY_PLATES = balanced("ovary_tour", tuple(OVARY))
HERD_PANELS = balanced("island_deer", tuple(HERDS))
PEA_PANELS = balanced("two_trait_peas", tuple(PEAS))


def growth(name: str) -> float:
    """Percent change of the herd in the year."""
    start, born, died = HERDS[name]
    return 100 * (born - died) / start
