"""POSN 2564 biology: solvers against the paper, stems re-read, and the plates' specs."""

from collections import Counter
from importlib import import_module
from random import Random

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures.registry import diagram_path
from otk.sets._support import assay_diagrams as assay
from otk.sets._support import bristle_diagrams as bristle
from otk.sets.biology.olympiad import posn2564 as sets

NUMBERS = tuple(range(1, 11))
FAMILIES = (assay.SORTED_PLATES, assay.TUBE_PANELS, assay.LANE_PLATES,
            assay.SPROUT_PANELS, assay.RESULT_PANELS, bristle.SECTION_PANELS,
            bristle.CHAIN_PANELS, bristle.GIANT_PANELS, bristle.KIND_PANELS,
            bristle.ENDOSPERM_PANELS)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: The stems each question's cases use.
PANEL_STEMS = {1: sets.SORTED_STEMS, 2: sets.TUBE_STEMS, 3: sets.SECTION_STEMS,
               4: sets.STOPPER_STEMS, 5: sets.BLOT_STEMS, 6: sets.SPROUT_STEMS,
               7: sets.GIANT_STEMS, 8: sets.KIND_STEMS, 9: sets.ENDOSPERM_STEMS,
               10: sets.RESULT_STEMS}


def solver(n):
    return import_module(f"otk.sheets.posn2564_biology.q{n:02d}")


def draw(n, seed):
    q = generate(f"biology.posn2564_q{n:02d}", Random(seed))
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
    assert shown(1) == "paired"  # ง
    assert shown(2) == "lactate"  # ง
    assert shown(3) == "centriole"  # ก
    assert shown(4) == "carrier"  # ค
    assert shown(5) == "dna"  # ค
    assert shown(6) == "warm"  # ง
    assert shown(7) == "dna"  # ก
    assert shown(8) == "cheek"  # ง
    assert shown(9) == "two_big"  # ค
    assert shown(10) == "glycoprotein"  # ก
    assert solver(1).paper() == ["ง"]
    assert solver(2).paper() == ["ง"]
    assert solver(3).paper() == ["ก"]
    assert solver(4).paper() == ["ค"]
    assert solver(5).paper() == ["ค"]
    assert solver(6).paper() == ["ง"]
    assert solver(7).paper() == ["ก"]
    assert solver(8).paper() == ["ง"]
    assert solver(9).paper() == ["ค"]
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


def test_the_assay_and_bristle_plates_draw_what_the_solvers_say():
    assert solver(1).FACTS == assay.SORTED
    assert solver(2).FACTS == assay.TUBES
    assert solver(3).FACTS == bristle.SECTIONS
    assert solver(4).FACTS == bristle.CHAINS
    assert solver(5).FACTS == assay.LANES
    assert solver(6).FACTS == assay.SPROUTS
    assert solver(7).FACTS == bristle.GIANTS
    assert solver(8).FACTS == bristle.KINDS
    assert solver(9).FACTS == bristle.ENDOSPERMS
    assert solver(10).FACTS == assay.RESULTS
