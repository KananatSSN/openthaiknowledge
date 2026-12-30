"""POSN 2561 biology: solvers against the paper, stems re-read, and the plates' specs."""

from collections import Counter
from importlib import import_module
from random import Random

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures.registry import diagram_path
from otk.sets._support import cellophane_diagrams as cellophane
from otk.sets._support import thirst_diagrams as thirst
from otk.sets._support import cilium_diagrams as cilium
from otk.sets._support import refuel_diagrams as refuel
from otk.sets.biology.olympiad import posn2561 as sets

NUMBERS = tuple(range(1, 21))
FAMILIES = (cilium.AIRWAY_PLATES, cilium.EVENT_PANELS, cilium.PILE_PANELS,
            cilium.POLLEN_PANELS, cilium.LINE_PLATES, refuel.FUEL_PLATES,
            refuel.STEP_PANELS, refuel.ROAD_PLATES, refuel.BLOCK_PANELS,
            refuel.DRINK_PANELS,
            cellophane.BAG_PANELS, cellophane.HAIR_PANELS, cellophane.SEX_PANELS,
            cellophane.CHART_PANELS, cellophane.HEAD_PANELS, cellophane.COUPLE_PANELS,
            thirst.WATER_PANELS, thirst.AXIS_PANELS, thirst.WORK_PANELS,
            thirst.LOBE_PLATES)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: The stems each question's cases use.
PANEL_STEMS = {1: sets.AIRWAY_STEMS, 2: sets.EVENT_STEMS, 3: sets.FUEL_STEMS,
               4: sets.STEP_STEMS, 5: sets.ROAD_STEMS, 6: sets.PILE_STEMS,
               7: sets.POLLEN_STEMS, 8: sets.LINE_STEMS, 9: sets.BLOCK_STEMS,
               10: sets.DRINK_STEMS,
               11: sets.BAG_STEMS, 12: sets.HAIR_STEMS, 13: sets.SEX_STEMS,
               14: sets.CHART_STEMS, 15: sets.HEAD_STEMS, 16: sets.COUPLE_STEMS,
               17: sets.WATER_STEMS, 18: sets.AXIS_STEMS, 19: sets.WORK_STEMS,
               20: sets.LOBE_STEMS}


def solver(n):
    return import_module(f"otk.sheets.posn2561_biology.q{n:02d}")


def draw(n, seed):
    q = generate(f"biology.posn2561_q{n:02d}", Random(seed))
    stem = " ".join(b.text for b in q.stem if b.kind == "text")
    picture = next((SPECS[b.asset_id] for b in q.stem if b.kind == "image"), None)
    choices = [" ".join(b.text for b in c.content) for c in q.choices]
    return stem, picture, choices[q.answer], choices


def shown(n):
    """The part the solver picks for the paper's own case."""
    m = solver(n)
    place = m.ANSWER - 1 if isinstance(m.ANSWER, int) else "ABCD".index(m.ANSWER)
    return m.PARAMS["parts"][place]


def test_the_papers_own_answers():
    assert shown(1) == "cilium"  # ข
    assert shown(2) == "bud"  # ง
    assert shown(3) == "fat"  # ข
    assert shown(4) == "acid"  # ข
    assert shown(5) == "enter"  # ง
    assert shown(6) == "uphill"  # ค
    assert shown(7) == "second"  # ข
    assert shown(8) == "parting"  # ข
    assert shown(9) == "fat"  # ง
    assert shown(10) == "soy"  # ก
    assert solver(1).paper() == ["ข"]
    assert solver(2).paper() == ["ง"]
    assert solver(3).paper() == ["ข"]
    assert solver(4).paper() == ["ข"]
    assert solver(5).paper() == ["ง"]
    assert solver(6).paper() == ["ค"]
    assert solver(7).paper() == ["ข"]
    assert solver(8).paper() == ["ข"]
    assert solver(9).paper() == ["ง"]
    assert solver(10).paper() == ["ก"]


@pytest.mark.parametrize("n", NUMBERS)
def test_two_methods_agree(n):
    m = solver(n)
    for params in (m.PARAMS, *m.VARIANTS):
        assert m.solve(**params) == m.check(**params) is not None


@pytest.mark.parametrize("n", NUMBERS)
def test_answers_follow_from_the_stem_and_picture(n):
    check = solver(n).check
    for seed in range(120):
        stem, spec, answer, choices = draw(n, seed)
        assert len(set(choices)) == 4
        case, = (c for c, words in PANEL_STEMS[n].items() if words == stem)
        found = check(case=case, parts=spec.parts)
        assert answer == (f"หมายเลข {found}" if isinstance(found, int) else f"ภาพ {found}")


def test_ids_are_unique_and_every_part_stands_equally_often_in_every_place():
    assert len(SPECS) == sum(map(len, FAMILIES)) == 8 * len(FAMILIES)
    for family in FAMILIES:
        for place in range(4):
            assert set(Counter(spec.parts[place] for spec in family).values()) == {2}


@pytest.mark.parametrize("asset_id", [family[0].asset_id for family in FAMILIES])
def test_plates_are_sharp_and_keep_a_clear_margin(asset_id, tmp_path, monkeypatch):
    monkeypatch.setenv("GENERATOR_DIAGRAM_DIR", str(tmp_path))
    picture = Image.open(diagram_path(asset_id)).convert("L")
    assert picture.width >= 1200
    for box in ((0, 0, picture.width, 4), (0, 0, 4, picture.height),
                (0, picture.height - 4, picture.width, picture.height),
                (picture.width - 4, 0, picture.width, picture.height)):
        assert picture.crop(box).getextrema()[0] > 245


def test_the_cilium_and_refuel_plates_draw_what_the_solvers_say():
    assert solver(1).FACTS == cilium.AIRWAY
    assert solver(2).FACTS == cilium.EVENTS
    assert solver(3).FACTS == refuel.FUELS
    assert solver(4).FACTS == refuel.STEPS
    assert solver(5).FACTS == refuel.ROAD
    assert solver(6).FACTS == cilium.PILES
    assert solver(7).FACTS == cilium.POLLEN
    assert solver(8).FACTS == cilium.LINE
    assert solver(9).FACTS == refuel.BLOCKS
    assert solver(10).FACTS == refuel.DRINKS
    assert shown(11) == "sorted"  # -
    assert shown(12) == "later"  # ง
    assert shown(13) == "son_shows"  # ค
    assert shown(14) == "smooth"  # ง
    assert shown(15) == "bald_woman"  # ข
    assert shown(16) == "quarter"  # ง
    assert shown(17) == "dry"  # ก
    assert shown(18) == "no_tsh"  # ค
    assert shown(19) == "night"  # ง
    assert shown(20) == "kidney"  # ค
    assert solver(11).paper() == []
    assert solver(12).paper() == ["ง"]
    assert solver(13).paper() == ["ค"]
    assert solver(14).paper() == ["ง"]
    assert solver(15).paper() == ["ข"]
    assert solver(16).paper() == ["ง"]
    assert solver(17).paper() == ["ก"]
    assert solver(18).paper() == ["ค"]
    assert solver(19).paper() == ["ง"]
    assert solver(20).paper() == ["ค"]


def test_the_cellophane_and_thirst_plates_draw_what_the_solvers_say():
    assert solver(11).FACTS == cellophane.BAGS
    assert solver(12).FACTS == cellophane.HAIRS
    assert solver(13).FACTS == cellophane.SEXES
    assert solver(14).FACTS == cellophane.CHARTS
    assert solver(15).FACTS == cellophane.HEADS
    assert solver(16).FACTS == cellophane.COUPLES
    assert solver(17).FACTS == thirst.WATER
    assert solver(18).FACTS == thirst.AXES
    assert solver(19).FACTS == thirst.WORK
    assert solver(20).FACTS == thirst.LOBE
