"""POSN 2568 biology: solvers against the paper, stems re-read, and the plates' specs."""

from collections import Counter
from importlib import import_module
from random import Random

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures.registry import diagram_path
from otk.sets._support import compound_diagrams as compound
from otk.sets._support import inquiry_diagrams as inquiry
from otk.sets.biology.olympiad import posn2568 as sets

NUMBERS = tuple(range(1, 11))
FAMILIES = (compound.LIPID_PANELS, compound.SUGAR_PANELS, compound.SIDE_CHAIN_PANELS,
            compound.WATER_PLATES, compound.ENERGY_GRAPHS, inquiry.REPORT_PANELS,
            inquiry.WELL_PANELS, inquiry.DESIGN_PANELS, inquiry.ELEMENT_PANELS,
            inquiry.UPTAKE_GRAPHS)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: The stems each question's cases use.
PANEL_STEMS = {1: sets.REPORT_STEMS, 2: sets.WELL_STEMS, 3: sets.DESIGN_STEMS,
               4: sets.LIPID_STEMS, 5: sets.SUGAR_STEMS, 6: sets.SIDE_CHAIN_STEMS,
               7: sets.ELEMENT_STEMS, 8: sets.WATER_STEMS, 9: sets.ENERGY_STEMS,
               10: sets.UPTAKE_STEMS}


def solver(n):
    return import_module(f"otk.sheets.posn2568_biology.q{n:02d}")


def draw(n, seed):
    q = generate(f"biology.posn2568_q{n:02d}", Random(seed))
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
    assert shown(1) == "honest"  # ค
    assert shown(2) == "fair"  # ง
    assert shown(3) == "test"  # ง
    assert shown(4) == "bent_oil"  # ข
    assert shown(5) == "maltose"  # ก
    assert shown(6) == "tyrosine"  # ข
    assert shown(7) == "carbohydrate"  # ก
    assert shown(8) == "hydrogen_bond"  # ง
    assert shown(9) == "enzyme_barrier"  # ก
    assert shown(10) == "carrier"  # ข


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


def test_the_inquiry_and_compound_plates_draw_what_the_solvers_say():
    book = inquiry.NOTEBOOK
    for kind, points in inquiry.REPORTS.items():
        found = (len(book.keys() - points.keys()), sum(points.get(k, v) != v for k, v in book.items()), len(points.keys() - book.keys()))
        assert solver(1).FACTS[kind] == found
    for kind, (first, second) in inquiry.WELLS.items():
        assert solver(2).FACTS[kind] == tuple(a != b for a, b in zip(first, second))
    assert compound.SUGARS == solver(5).FACTS
    for kind, atoms in inquiry.FORMULAS.items():
        assert solver(7).FACTS[kind] == tuple(atoms.get(atom, 0) for atom in "CHONPS")
        assert abs(sum(inquiry.shares(kind).values()) - 100) < 1e-9
    for kind, ends in compound.ENERGY_ARROWS.items():
        assert solver(9).FACTS[kind] == tuple(compound.LEVELS[name] for name in ends)
    for glucose in (1, 5, 20, 60):
        normal = inquiry.uptake("carrier", glucose)
        assert inquiry.uptake("twice_carriers", glucose) == 2 * normal
        assert inquiry.uptake("lipid_only", glucose) < inquiry.uptake("competitor", glucose) < normal
