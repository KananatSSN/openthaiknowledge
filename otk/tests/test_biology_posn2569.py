"""POSN 2569 biology: solvers against the paper, stems re-read, and the plates' specs."""

from collections import Counter
from importlib import import_module
from random import Random
import re

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures import molecule_pictures
from otk.pictures.registry import diagram_path
from otk.sets._support import microscope_diagrams as scopes
from otk.sets._support import molecule_diagrams as molecules
from otk.sets.biology.olympiad import posn2569 as sets

NUMBERS = tuple(range(1, 11))
FAMILIES = (molecules.STORE_PANELS, molecules.TAIL_PANELS, molecules.RNASE_PANELS, molecules.GLUCAN_PANELS,
            molecules.CHANGE_PANELS, scopes.VIEW_PANELS, scopes.MICROMETERS, scopes.SCOPE_PANELS,
            scopes.SKELETON_PANELS, scopes.EGG_PANELS)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: Questions whose choices are the four panels, and the stems their cases use.
PANEL_STEMS = {1: sets.STORE_STEMS, 2: sets.TAIL_STEMS, 3: sets.RNASE_STEMS, 4: sets.GLUCAN_STEMS,
               5: sets.CHANGE_STEMS, 6: sets.VIEW_STEMS, 8: sets.SCOPE_STEMS, 9: sets.SKELETON_STEMS,
               10: sets.EGG_STEMS}


def solver(n):
    return import_module(f"otk.sheets.posn2569_biology.q{n:02d}")


def draw(n, seed):
    q = generate(f"biology.posn2569_q{n:02d}", Random(seed))
    stem = " ".join(b.text for b in q.stem if b.kind == "text")
    picture = next((SPECS[b.asset_id] for b in q.stem if b.kind == "image"), None)
    choices = [" ".join(b.text for b in c.content) for c in q.choices]
    return stem, picture, choices[q.answer], choices


def shown(n):
    """The part the solver picks for the paper's own case."""
    m = solver(n)
    return m.PARAMS["parts"]["ABCD".index(m.ANSWER)]


def test_the_papers_own_answers():
    assert shown(1) == "glycogen"                      # ง disturbs the water balance least
    assert shown(2) == "three_double"                  # ง B needs fatty acids 4 or 5
    assert solver(2).solve(case="hot") == "A"          # ... and A needs 1 or 2
    # ค is false: the chain with every S-S bond intact has still lost its shape to urea
    assert solver(3).FACTS["unfolded_linked"][:2] == (False, 4)
    assert shown(4) == "cellulose"                     # ก
    assert shown(5) == "harmful_swap"                  # ข the sequence decides the fold
    assert shown(6) == "larger_even"                   # ข open the diaphragm
    assert solver(7).ANSWER == 75                      # ค
    assert [solver(8).PICTURE[c] for c in ("live cell", "whole insect", "pollen surface")] == [
        "compound", "stereo", "sem"]                   # ก
    assert shown(9) == "spindle"                       # ค tubulin
    assert shown(10) == "metaphase2"                   # ข is false: two chromatids each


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
        if n == 7:
            length = int(re.search(r"ยาว (\d+) ช่อง", stem)[1])
            assert answer == f"{check(spec.stage, spec.microns, spec.ocular, length)} µm"
        else:
            case, = (c for c, words in PANEL_STEMS[n].items() if words == stem)
            assert answer == f"ภาพ {check(case=case, parts=spec.parts)}"


def test_ids_are_unique_and_every_part_stands_equally_often_in_every_place():
    assert len(SPECS) == sum(map(len, FAMILIES)) == 80
    for family in FAMILIES:
        if family is scopes.MICROMETERS:
            continue
        for place in range(4):
            assert set(Counter(spec.parts[place] for spec in family).values()) == {2}


def test_the_drawn_tails_bend_once_for_each_double_bond_and_reach_less_far():
    reach = []
    for doubles, _ in molecules.TAILS.values():
        spots, bends = molecule_pictures._tail(0, 0, 1, doubles, 1)
        assert len(spots) == 18 and len(bends) == doubles
        reach.append(max(y for _, y in spots))
    assert reach == sorted(reach, reverse=True)


def test_solvers_and_plates_hold_the_same_numbers():
    for part, count in molecules.STORES.items():
        assert molecules.GLUCOSE_UNITS // solver(1).CHAIN[part] == count
    assert solver(2).MELTING == dict(molecules.TAILS.values())
    assert solver(6).VIEW == scopes.VIEWS


@pytest.mark.parametrize("asset_id", [family[0].asset_id for family in FAMILIES])
def test_plates_are_sharp_and_keep_a_clear_margin(asset_id, tmp_path, monkeypatch):
    monkeypatch.setenv("GENERATOR_DIAGRAM_DIR", str(tmp_path))
    picture = Image.open(diagram_path(asset_id)).convert("L")
    assert picture.width >= 1200
    for box in ((0, 0, picture.width, 4), (0, 0, 4, picture.height),
                (0, picture.height - 4, picture.width, picture.height),
                (picture.width - 4, 0, picture.width, picture.height)):
        assert picture.crop(box).getextrema()[0] > 245
