"""POSN 2565 biology: solvers against the paper, stems re-read, and the plates' specs."""

from collections import Counter
from importlib import import_module
from random import Random

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures.registry import diagram_path
from otk.sets._support import border_diagrams as border
from otk.sets._support import ferment_diagrams as ferment
from otk.sets.biology.olympiad import posn2565 as sets

NUMBERS = tuple(range(1, 11))
FAMILIES = (border.DUTY_PANELS, border.MOLECULE_PLATES, border.DOOR_PANELS,
            border.SUGAR_PANELS, border.WAY_PANELS, ferment.LOOP_PLATES,
            ferment.FOUND_PANELS, ferment.FUEL_PANELS, ferment.COLCHICINE_PANELS,
            ferment.KIND_PANELS)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: The stems each question's cases use.
PANEL_STEMS = {1: sets.DUTY_STEMS, 2: sets.MOLECULE_STEMS, 3: sets.LOOP_STEMS,
               4: sets.FOUND_STEMS, 5: sets.DOOR_STEMS, 6: sets.FUEL_STEMS,
               7: sets.COLCHICINE_STEMS, 8: sets.KIND_STEMS, 9: sets.SUGAR_STEMS,
               10: sets.WAY_STEMS}


def solver(n):
    return import_module(f"otk.sheets.posn2565_biology.q{n:02d}")


def draw(n, seed):
    q = generate(f"biology.posn2565_q{n:02d}", Random(seed))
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
    assert shown(1) == "barrier"  # ค
    assert shown(2) == "glycoprotein"  # ง
    assert shown(3) == "nad"  # ข
    assert shown(4) == "both"  # ก
    assert shown(5) == "electrons"  # ง
    assert shown(6) == "sixteen"  # ง
    assert shown(7) == "scattered"  # ง
    assert shown(8) == "protein"  # ข
    assert shown(9) == "chitin"  # ค
    assert shown(10) == "golgi"  # ค
    assert solver(1).paper() == ["ค"]
    assert solver(4).paper() == ["ก"]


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


def test_the_border_and_ferment_plates_draw_what_the_solvers_say():
    assert solver(1).FACTS == border.DUTIES
    assert solver(2).FACTS == border.MOLECULES
    assert solver(3).FACTS == ferment.LOOP
    assert solver(4).FACTS == ferment.FOUND
    assert solver(5).FACTS == border.DOORS
    assert solver(6).FACTS == ferment.FUEL
    assert {name: ferment.acetyl(name) for name in ferment.FUEL} == {"glucose": 2, "eight": 4, "twelve": 6, "sixteen": 8}
    assert solver(7).FACTS == ferment.CELLS
    assert solver(8).FACTS == ferment.KINDS
    assert solver(9).FACTS == border.SUGARS
    assert solver(10).FACTS == border.WAYS
