"""What the stomach, blood and circulation plates show.

Drawn by ``otk.pictures.physiology_pictures``. A question reads its answer from
the same spec the picture is drawn from.
"""

from __future__ import annotations

from itertools import permutations
from typing import NamedTuple

from .process_diagrams import Marked, marked

GASTRIC_CELLS = ("mucous", "parietal", "chief", "g_cell")
FLOW_QUANTITIES = ("pressure", "velocity", "area")
CO2_ROUTES = ("dissolved", "carbamino", "enzyme", "bicarbonate")
VALVES = ("tricuspid", "pulmonary", "bicuspid", "aortic")
CLOTTING = ("prothrombin", "thrombin", "fibrinogen", "fibrin")


class PackedCells(NamedTuple):
    """Spun blood: red cells fill ``cells`` percent of the column, from the bottom."""
    asset_id: str
    cells: int


#: Blood glucose at the marked points, mg/dL.
GLUCOSE_LEVELS = {"high": 160, "low": 55}


class GlucoseCurve(NamedTuple):
    """Blood glucose over a day. ``marks`` gives the state at A and at B, in time order."""
    asset_id: str
    states: tuple[str, str]
    letters: tuple[str, str]

    def state_at(self, letter: str) -> str:
        return self.states[self.letters.index(letter)]

    def level_at(self, letter: str) -> int:
        return GLUCOSE_LEVELS[self.state_at(letter)]


class Single(NamedTuple):
    asset_id: str


GASTRIC_GLANDS = marked("gastric_gland", GASTRIC_CELLS)
FLOW_CURVES = marked("vessel_flow_curves", FLOW_QUANTITIES)
CO2_PLATES = marked("co2_transport", CO2_ROUTES)
HEART_VALVES = marked("heart_valves", VALVES)
CLOTTING_PLATES = marked("clotting", CLOTTING)
SPUN_BLOOD = tuple(PackedCells(f"spun_blood_{n}", n) for n in (30, 35, 40, 45, 55, 60))
GLUCOSE_CURVES = tuple(
    GlucoseCurve(f"glucose_curve_{states[0]}_first_{''.join(letters).lower()}", states, letters)
    for states in (("high", "low"), ("low", "high")) for letters in permutations("AB"))
CIRCULATION_MAP = (Single("circulation_map"),)

__all__ = ["Marked", "GASTRIC_GLANDS", "FLOW_CURVES", "CO2_PLATES", "HEART_VALVES",
           "CLOTTING_PLATES", "SPUN_BLOOD", "GLUCOSE_CURVES", "CIRCULATION_MAP"]
