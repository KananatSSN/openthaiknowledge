"""POSN 2560 biology: solvers against the paper, stems re-read, and the plates' specs."""

from fractions import Fraction
from importlib import import_module
from random import Random
import re

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures import cell_pictures
from otk.pictures.registry import diagram_path
from otk.sets._support import cell_diagrams as cd

NUMBERS = (1, 2, 4, 5, 7, 12, 15, 16, 17, 20)
SPECS = {spec.asset_id: spec for spec in (
    *cd.ANIMAL_CELLS, *cd.PLANT_CELLS, *cd.MEIOSIS_PANELS, *cd.ATP_ORGANELLES,
    *cd.OSMOSIS_GRAPHS, *cd.LINKAGE_PAIRS)}


def solver(n):
    return import_module(f"otk.sheets.posn2560_biology.q{n:02d}")


def draw(n, seed):
    q = generate(f"biology.posn2560_q{n:02d}", Random(seed))
    stem = " ".join(b.text for b in q.stem if b.kind == "text")
    picture = next((SPECS[b.asset_id] for b in q.stem if b.kind == "image"), None)
    choices = [" ".join(b.text for b in c.content) for c in q.choices]
    return stem, picture, choices[q.answer], choices


def test_the_papers_own_answers():
    assert solver(1).ANSWER == 1                       # ก nucleolus
    assert solver(2).ANSWER == 4                       # ง plasmodesmata
    assert solver(4).ANSWER == "CBAD"                  # ค
    assert solver(5).ANSWER[0] == 320                  # ง
    assert solver(12).ANSWER == (36, 62, 31)           # ข
    assert solver(15).ANSWER == (0.2, "water")         # ก hypotonic outside, turgor rises
    assert solver(16).ANSWER == ("short", "short")     # ก
    assert solver(17).ANSWER == ("coupling", 20)       # ค linked, few recombinants
    assert solver(20).ANSWER == Fraction(3, 16)        # ข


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
        if n in (1, 2):
            assert answer == f"หมายเลข {check(parts=spec.parts())}"
        elif n == 4:
            assert answer.replace(" → ", "") == check(stages=spec.stages)
        elif n == 5:
            seeds = int(re.search(r"มะเขือเทศ ([\d,]+) เมล็ด", stem)[1].replace(",", ""))
            assert seeds % 4 == 0
            assert answer == "{:,} และ {:,} เซลล์".format(*check(seeds=seeds))
        elif n == 7:
            by_place = dict(spec.labels)
            pairs = check(letters=tuple(by_place[c] for c in cd.COMPARTMENTS))
            assert re.findall("[A-D]", answer) == list("".join(pairs))
        elif n == 12:
            chain = re.search(r"((?:G\w\w – )+G\w\w) ", stem)[1].split(" – ")
            plain = answer.translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789"))
            assert tuple(map(int, re.findall(r"\d+", plain))) == check(units=len(chain))
        elif n == 15:
            inside = float(re.search(r"([\d.]+) M", stem)[1])
            options = tuple({float(re.match(r"[\d.]+", c)[0]) for c in choices})
            outside, _ = check(trend=spec.trend, inside=inside, options=options)
            assert answer.startswith(f"{outside:.1f} M โดยน้ำออสโมซิส")
        elif n == 16:
            birds = [("male" if "ตัวผู้" in sex else "female", genes) for sex, genes in
                     re.findall(r"เป็นไก่(ตัวผู้|ตัวเมีย)จีโนไทป์ (\w\w)", stem)]
            names = {"short": "ขนหางสั้น", "long": "ขนหางยาว"}
            a, b = check(birds=tuple(birds))
            assert answer == f"A {names[a]} และ B {names[b]}"
        elif n == 17:
            phase, distance = check(counts=tuple(map(int, re.findall(r"(\d+) ตัว", stem))))
            number, cm = map(int, re.findall(r"\d+", answer))
            assert spec.phases[number - 1] == phase and cm == distance
        else:
            mother, father = re.findall(r"มีจีโนไทป์ (\w\w)", stem)
            asked = stem.split("ลูกคนหนึ่งจะเป็น")[1]
            assert Fraction(answer) == check(
                mother=mother, father=father, sex="son" if "ลูกชาย" in asked else "daughter",
                bald="หัวไม่ล้าน" not in asked, haemophilia="และเป็นฮีโมฟีเลีย" in asked)


def test_every_label_has_a_place_on_its_plate():
    for specs, places in ((cd.ANIMAL_CELLS, cell_pictures.ANIMAL_PLACES),
                          (cd.PLANT_CELLS, cell_pictures.PLANT_PLACES)):
        for spec in specs:
            assert {part for part, _ in spec.labels} <= set(places)
            assert sorted(number for _, number in spec.labels) == [1, 2, 3, 4]


def test_ids_are_unique_and_no_panel_shows_the_answer_order():
    assert len(SPECS) == sum(map(len, (cd.ANIMAL_CELLS, cd.PLANT_CELLS, cd.MEIOSIS_PANELS,
                                       cd.ATP_ORGANELLES, cd.OSMOSIS_GRAPHS, cd.LINKAGE_PAIRS)))
    for spec in cd.MEIOSIS_PANELS:
        assert solver(4).solve(stages=spec.stages) != "ABCD"


@pytest.mark.parametrize("asset_id", [
    cd.ANIMAL_CELLS[0].asset_id, cd.PLANT_CELLS[0].asset_id, cd.MEIOSIS_PANELS[0].asset_id,
    cd.ATP_ORGANELLES[0].asset_id, cd.OSMOSIS_GRAPHS[0].asset_id, cd.LINKAGE_PAIRS[0].asset_id])
def test_plates_are_sharp_and_keep_a_clear_margin(asset_id, tmp_path, monkeypatch):
    monkeypatch.setenv("GENERATOR_DIAGRAM_DIR", str(tmp_path))
    picture = Image.open(diagram_path(asset_id)).convert("L")
    assert picture.width >= 1200
    for box in ((0, 0, picture.width, 4), (0, 0, 4, picture.height),
                (0, picture.height - 4, picture.width, picture.height),
                (picture.width - 4, 0, picture.width, picture.height)):
        assert picture.crop(box).getextrema()[0] > 245


def test_a_printed_plate_is_wide_enough_to_read_its_labels(tmp_path):
    from otk.core.render import pdf

    plate, small = tmp_path / "plate.png", tmp_path / "small.png"
    Image.new("RGB", (1200, 830), "white").save(plate)
    Image.new("RGB", (480, 332), "white").save(small)
    assert pdf._image_dims(plate, 0.84, pdf._FLOW_IMAGE_H)[1] > 0.2
    assert pdf._image_dims(small, 0.84, pdf._FLOW_IMAGE_H)[1] <= pdf._FLOW_IMAGE_H


def test_symbols_missing_from_a_thai_font_fall_back():
    import matplotlib
    from otk.core.render import pdf
    from otk.core.worksheet import Worksheet

    with matplotlib.rc_context():
        pdf._apply_font(Worksheet(generators={"biology.posn2560_q07": 1}, font_family="Tahoma"))
        assert matplotlib.rcParams["font.family"] == ["Tahoma", "DejaVu Sans"]
