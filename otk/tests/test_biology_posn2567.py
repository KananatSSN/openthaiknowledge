"""POSN 2567 biology: solvers against the paper, stems re-read, and the plates' specs."""

from collections import Counter
from importlib import import_module
from random import Random

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures.registry import diagram_path
from otk.sets._support import carbon_diagrams as carbon
from otk.sets._support import onset_diagrams as onset
from otk.sets.biology.olympiad import posn2567 as sets

NUMBERS = tuple(range(1, 11))
FAMILIES = (carbon.ROAD_PLATES, carbon.ACID_PANELS, carbon.LEDGER_PANELS,
            carbon.CHANGE_PLATES, carbon.POLYMER_PANELS, onset.DIVIDING_PANELS,
            onset.ORGANELLE_PANELS, onset.CHROMOSOME_PANELS, onset.BOND_PANELS,
            onset.ROUTE_PANELS)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: The stems each question's cases use.
PANEL_STEMS = {1: sets.DIVIDING_STEMS, 2: sets.ORGANELLE_STEMS, 3: sets.ROAD_STEMS,
               4: sets.ACID_STEMS, 5: sets.LEDGER_STEMS, 6: sets.AMINO_CHANGE_STEMS,
               7: sets.PAIRED_STEMS, 8: sets.BOND_STEMS, 9: sets.POLYMER_STEMS,
               10: sets.ROUTE_STEMS}


def solver(n):
    return import_module(f"otk.sheets.posn2567_biology.q{n:02d}")


def draw(n, seed):
    q = generate(f"biology.posn2567_q{n:02d}", Random(seed))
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
    assert shown(1) == "plant_anaphase"  # ข
    assert shown(2) == "etioplast"  # ง
    assert shown(3) == "release"  # ค
    assert shown(4) == "ketoglutarate"  # ก
    assert shown(5) == "yeast"  # ก
    assert shown(6) == "deamination"  # ก
    assert shown(7) == "pachytene"  # ข
    assert shown(8) == "ester"  # ง
    assert shown(9) == "cellulose"  # ข
    assert shown(10) == "chloride"  # ง
    assert solver(5).paper() == ["ก"]
    assert solver(10).paper() == ["ง"]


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


def test_the_onset_and_carbon_plates_draw_what_the_solvers_say():
    assert solver(4).FACTS == carbon.ACIDS
    assert solver(5).FACTS == carbon.LEDGERS
    assert solver(7).FACTS == onset.CHROMOSOMES
    assert solver(10).FACTS == onset.ROUTES
    for number, parts in ((1, onset.DIVIDING), (2, onset.ORGANELLES), (3, carbon.ROAD), (6, carbon.CHANGES), (8, onset.BONDS), (9, carbon.POLYMERS)):
        assert tuple(solver(number).FACTS) == parts
