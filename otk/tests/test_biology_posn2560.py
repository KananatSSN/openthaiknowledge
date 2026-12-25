"""POSN 2560 biology: solvers against the paper, stems re-read, and the plates' specs."""

from fractions import Fraction
from importlib import import_module
from random import Random
import re

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures import cell_pictures, physiology_pictures, plant_pictures, process_pictures
from otk.pictures.registry import diagram_path
from otk.sets._support import cell_diagrams as cd
from otk.sets._support import physiology_diagrams as hd
from otk.sets._support import plant_diagrams as fd
from otk.sets._support import process_diagrams as pd
from otk.sets.biology.olympiad import posn2560 as sets

NUMBERS = tuple(range(1, 41))
WAVE_2 = (*pd.CELL_JUNCTIONS, *pd.RESPIRATION_MAPS, *pd.POLYMER_PANELS, *pd.STEROID_PANELS,
          *pd.TRANSPORT_PANELS, *pd.INHERITANCE_CROSSES, *pd.POLYGENE_BARS)
WAVE_3 = (*hd.GASTRIC_GLANDS, *hd.FLOW_CURVES, *hd.CO2_PLATES, *hd.HEART_VALVES,
          *hd.CLOTTING_PLATES, *hd.SPUN_BLOOD, *hd.GLUCOSE_CURVES, *hd.CIRCULATION_MAP)
WAVE_4 = (*fd.MOVEMENT_PANELS, *fd.HORMONE_MAPS, *fd.STOMA_CHANGES, *fd.LIFE_CYCLES,
          *fd.WOOD_SECTIONS, *fd.SECTION_PANELS, *fd.EMBRYO_SACS, *fd.FRUIT_SECTIONS)
SPECS = {spec.asset_id: spec for spec in (
    *WAVE_2, *WAVE_3, *WAVE_4, *cd.ANIMAL_CELLS, *cd.PLANT_CELLS, *cd.MEIOSIS_PANELS, *cd.ATP_ORGANELLES,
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
    assert solver(3).PARAMS["parts"][solver(3).ANSWER - 1] == "gap"                 # ง
    assert solver(6).ANSWER == "NAD⁺"                                               # ก
    assert solver(8).PARAMS["parts"][solver(8).ANSWER - 1] == "acetyl_coa"          # ข, into Krebs
    assert solver(9).ANSWER[1] == 0                    # ข is the false one: no FADH2
    assert solver(10).ANSWER == (8, 7)                 # ค is the false one: two carbons a round
    assert solver(11).ANSWER[1] == "fungal wall"       # ก row 1; rows 2 and 3 fail on these:
    assert solver(11).SHAPE["cellulose"][1] is False and solver(11).SHAPE["chitin"][2] is True
    q13 = solver(13)                                   # ข same rings, different groups
    assert q13.rings("testosterone") == q13.rings("estradiol") == 4
    assert q13.formula("testosterone") != q13.formula("estradiol")
    assert solver(14).SHOWS["pectin"] == "exocytosis"  # ค
    assert solver(18).ANSWER == "XR"                   # ง
    assert len(solver(19).VARIANTS) == 3               # ง all three statements; recast as a chart
    assert solver(21).CELL_FOR["steroid"] == "mucous"  # ง less mucus, so the wall is wounded
    assert solver(22).ANSWER == 2                      # ข neutrophil
    speed, pressure = solver(23).SPEED, solver(23).PRESSURE
    assert speed[1] < speed[0] and speed[4] > speed[3] and pressure[0] > pressure[1]     # ข
    assert solver(24).ANSWER == 3                      # ค honeybee
    assert set(solver(25).SHARE) == {"dissolved", "carbamino", "bicarbonate"}            # ก
    assert solver(26).LEAK["systolic falls"] == "bicuspid"                               # ง
    assert solver(27).ANSWER == Fraction(22, 10)       # ก
    assert solver(28).ROLE["makes fibrin"] == "thrombin"                                 # ค
    assert {solver(29).solve(level=v)[1] for v in (160, 55)} == {"stores", "releases"}  # ก
    assert solver(30).ANSWER == ("liver", "heart", "lungs", "heart")                     # ข
    assert solver(31).FACTS["mimosa"][1] is False      # ง the pulvinus has no set direction
    assert solver(32).PATH["auxin"][:2] == ("shoot tip", "root")                         # ก
    assert solver(32).PATH["cytokinin"][2] == "xylem"  # so not ง
    assert solver(33).ANSWER == ("in", "in")           # ค
    assert solver(34).HORMONE["dormancy"] == "abscisic_acid"                             # ค
    assert solver(35).CHANGE["meiosis"][:2] == (2, 1)  # ก
    assert solver(36).INWARDS[0][0] == "phloem"        # ค bark holds more than cork
    assert solver(37).LOOKS["dicot_root"][1] == "star" and solver(37).LOOKS["monocot_root"][1] == "ring"
    assert [solver(38).SAC[p][0] for p in ("antipodal", "polar", "synergid", "egg")] == [3, 2, 2, 1]  # ข
    assert (solver(39).BECOMES["ovary wall"], solver(39).BECOMES["integument"]) == (
        "pericarp", "seed_coat")                       # ค
    assert solver(40).KIND["castor"] == solver(40).KIND["maize"] == "endosperm"          # ง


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
        elif n == 3:
            job = next(j for j, words in sets.JUNCTION_JOBS.items() if words in stem)
            assert answer == f"หมายเลข {check(job=job, parts=spec.parts)}"
        elif n == 6:
            assert answer == check(reaction=next(r for r, w in sets.CARRIER_STEMS.items() if w == stem))
        elif n == 8:
            food = next(f for f, words in sets.FOODS.items() if words in stem)
            assert answer == f"หมายเลข {check(food=food, parts=spec.parts)}"
        elif n == 9:
            start, number = re.search(r"เริ่มจาก (\w+) (\d+) โมเลกุล", stem).groups()
            made = check(pyruvates=int(number) * (2 if start == "glucose" else 1))
            assert answer == "NADH {}, FADH₂ {}, CO₂ {}".format(*made)
        elif n == 10:
            given = int(re.search(r"(?:คาร์บอน|acetyl CoA) (\d+)", stem)[1])
            from_carbons = "ที่มีคาร์บอน" in stem
            acetyl, rounds = check(carbons=given if from_carbons else 2 * given)
            count, cuts = map(int, re.findall(r"\d+", answer))
            assert cuts == rounds and count == (acetyl if from_carbons else 2 * acetyl)
        elif n == 11:
            name = next(k for k, v in sets.POLYMER_TH.items() if f"คือ{v}" in stem)
            letter, wall = check(name=name, parts=spec.parts)
            assert answer == f"ภาพ {letter} พบใน{sets.WALLS[wall]}"
        elif n == 13:
            name = "estradiol" if "estradiol" in stem else "testosterone"
            assert answer == f"ภาพ {check(name=name, parts=spec.parts)}"
        elif n == 14:
            event = next(e for e, words in sets.EVENTS.items() if words in stem)
            assert answer == f"ภาพ {check(event=event, parts=spec.parts)}"
        elif n == 18:
            shares = {parent: rest for parent, *rest in spec.crosses}
            mode = check(shares=(*shares["father"], *shares["mother"]))
            assert mode == spec.mode and answer == sets.MODE_NAMES[mode]
        elif n == 19:
            total = int(re.search(r"ทั้งหมด ([\d,]+)", stem)[1].replace(",", ""))
            pairs, count = check(classes=2 * spec.pairs + 1, total=total)
            assert answer.startswith(f"{pairs} คู่ และ {count:,} ")
        elif n in (21, 25, 26, 28, 31, 35, 36, 38, 39):
            words, key = {21: (sets.GASTRIC_STEMS, "case"), 25: (sets.CO2_STEMS, "fact"),
                          26: (sets.LEAK_STEMS, "effect"), 28: (sets.CLOTTING_STEMS, "role"),
                          31: (sets.MOVEMENT_STEMS, "case"), 35: (sets.CYCLE_STEMS, "case"),
                          36: (sets.WOOD_STEMS, "case"), 38: (sets.SAC_STEMS, "case"),
                          39: (sets.FRUIT_STEMS, "origin")}[n]
            asked = [k for k, w in words.items() if stem.endswith(w)]
            assert len(asked) == 1
            shown = "ภาพ" if n == 31 else "หมายเลข"
            assert answer == f"{shown} {check(**{key: asked[0]}, parts=spec.parts)}"
        elif n == 32:
            hormone = next(k for k, w in sets.HORMONE_TH.items() if stem.endswith(w))
            assert answer == f"หมายเลข {check(hormone=hormone, parts=spec.parts)}"
        elif n == 33:
            before, after = spec.widths()
            ways = {w: k for k, w in sets.DIRECTION_TH.items()}
            assert tuple(ways[w] for w in re.findall("เข้าสู่|ออกจาก", answer)) == check(
                before=before, after=after)
        elif n == 34:
            case = next(k for k, w in sets.HORMONE_STEMS.items() if w == stem)
            assert answer == sets.HORMONE_TH[check(case=case)].split(" (")[0]
        elif n == 37:
            section = next(k for k, w in sets.SECTION_TH.items() if stem.endswith(w))
            assert answer == f"ภาพ {check(section=section, parts=spec.parts)}"
        elif n == 40:
            items = tuple(next(k for k, w in sets.PLANTS_TH.items() if w == c) for c in choices)
            kind = next(k for k, w in sets.STORE_STEMS.items() if w == stem)
            assert answer == choices[check(items=items, kind=kind) - 1]
        elif n == 22:
            events = tuple(next(e for e, w in sets.DIGESTION_EVENTS.items() if w == c) for c in choices)
            assert answer == choices[check(events=events, inside="ภายในเซลล์" in stem) - 1]
        elif n == 23:
            names = {w: k for k, w in sets.FLOW_TH.items()}
            first, second = re.match(r"(.+)คือ [ABC] และ(.+)คือ [ABC]$", answer).groups()
            assert tuple(re.findall("[ABC]", answer)) == check(
                ask=(names[first], names[second]), parts=spec.parts)
        elif n == 24:
            animals = tuple(next(a for a, w in sets.ANIMALS.items() if w == c) for c in choices)
            pigment = next(k for k, w in sets.PIGMENT_STEMS.items() if w == stem)
            assert answer == choices[check(animals=animals, pigment=pigment) - 1]
        elif n == 27:
            mass = int(re.search(r"มวล (\d+)", stem)[1])
            part = "plasma" if "มีพลาสมา" in stem else "cells"
            assert answer == f"{float(check(mass=mass, cells=spec.cells, part=part)):.2f} ลิตร"
        elif n == 29:
            hormone, work = check(level=spec.level_at(re.search(r"จุด ([AB])", stem)[1]))
            assert answer == f"ตับอ่อนหลั่ง {hormone} ตับเปลี่ยน{sets.LIVER_TH[work]}"
        elif n == 30:
            source = next(k for k, w in sets.GIVEN_BY.items() if w in stem)
            goal = re.search(r"พายาไปยัง(.+?)ต้องผ่าน", stem)[1]
            target = next(k for k, w in sets.ORGAN_TH.items() if w == goal)
            assert answer.split(" → ") == [sets.ORGAN_TH[s] for s in check(source=source, target=target)]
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
                                       cd.ATP_ORGANELLES, cd.OSMOSIS_GRAPHS, cd.LINKAGE_PAIRS))) + len(WAVE_2 + WAVE_3 + WAVE_4)
    for spec in cd.MEIOSIS_PANELS:
        assert solver(4).solve(stages=spec.stages) != "ABCD"


@pytest.mark.parametrize("asset_id", [
    cd.ANIMAL_CELLS[0].asset_id, cd.PLANT_CELLS[0].asset_id, cd.MEIOSIS_PANELS[0].asset_id,
    cd.ATP_ORGANELLES[0].asset_id, cd.OSMOSIS_GRAPHS[0].asset_id, cd.LINKAGE_PAIRS[0].asset_id,
    *(specs[0].asset_id for specs in (
        pd.CELL_JUNCTIONS, pd.RESPIRATION_MAPS, pd.POLYMER_PANELS, pd.STEROID_PANELS,
        pd.TRANSPORT_PANELS, pd.INHERITANCE_CROSSES, pd.POLYGENE_BARS, hd.GASTRIC_GLANDS,
        hd.FLOW_CURVES, hd.CO2_PLATES, hd.CLOTTING_PLATES, hd.SPUN_BLOOD, hd.GLUCOSE_CURVES,
        hd.CIRCULATION_MAP, fd.MOVEMENT_PANELS, fd.HORMONE_MAPS, fd.STOMA_CHANGES, fd.LIFE_CYCLES,
        fd.WOOD_SECTIONS, fd.SECTION_PANELS, fd.EMBRYO_SACS, fd.FRUIT_SECTIONS))])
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


def test_every_steroid_drawing_has_the_real_formula():
    q13 = solver(13)
    for name, formula in q13.FORMULA.items():
        assert q13.formula(name) == formula and q13.rings(name) == 4


def test_every_junction_has_a_place_and_every_pattern_is_drawn():
    assert set(process_pictures.JUNCTION_PLACES) == set(pd.JUNCTIONS)
    assert {spec.mode for spec in pd.INHERITANCE_CROSSES} == set(pd.MODES)


def test_physiology_plates_place_every_part():
    assert set(physiology_pictures.GASTRIC_PLACES) == set(hd.GASTRIC_CELLS)
    assert set(physiology_pictures.CO2_BADGES) == set(hd.CO2_ROUTES)
    assert set(physiology_pictures.VALVE_PLACES) == set(hd.VALVES)
    assert set(physiology_pictures.CURVES) == set(hd.FLOW_QUANTITIES)


def test_the_drawn_flow_curves_have_the_shapes_of_the_data():
    q23, curves = solver(23), physiology_pictures.CURVES
    for name, data in (("pressure", q23.PRESSURE), ("velocity", q23.SPEED), ("area", q23.AREA)):
        middles = curves[name][1::2]                   # the middle of each vessel's zone
        assert sorted(range(5), key=middles.__getitem__)[0] == data.index(min(data))
        assert middles.index(max(middles)) == data.index(max(data))


def test_every_route_is_listed_under_the_path_it_takes():
    for route, journeys in sets.ROUTES.items():
        for source, target in journeys:
            assert solver(30).check(source=source, target=target) == route


def test_plant_plates_place_every_part():
    for places, parts in ((plant_pictures.ROUTE_BADGES, fd.HORMONE_ROUTES),
                          (plant_pictures.WOOD_PLACES, fd.WOOD_LAYERS),
                          (plant_pictures.SAC_PLACES, fd.EMBRYO_SAC),
                          (plant_pictures.FRUIT_PLACES, fd.FRUIT_PARTS)):
        assert set(places) == set(parts)
    assert tuple(solver(35).CHANGE) == fd.LIFE_STEPS and set(solver(37).LOOKS) == set(fd.SECTIONS)
