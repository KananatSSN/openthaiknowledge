"""POSN 2560 biology: solvers against the paper, stems re-read, and the plates' specs."""

from fractions import Fraction
from importlib import import_module
from random import Random
import re

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures import cell_pictures, diversity_pictures, nerve_pictures, physiology_pictures, plant_pictures, process_pictures
from otk.pictures.registry import diagram_path
from otk.sets._support import ecology_diagrams as yd
from otk.sets._support import embryo_diagrams as embryo
from otk.sets._support import environment_diagrams as surroundings
from otk.sets._support import evolution_diagrams as evo
from otk.sets._support import inheritance_diagrams as heirs
from otk.sets._support import hormone_diagrams as glands
from otk.sets._support import movement_diagrams as motion
from otk.sets._support import mendel_diagrams as peas
from otk.sets._support import cell_diagrams as cd
from otk.sets._support import diversity_diagrams as vd
from otk.sets._support import gene_diagrams as gd
from otk.sets._support import homeostasis_diagrams as bd
from otk.sets._support import nerve_diagrams as nd
from otk.sets._support import photosynthesis_diagrams as ld
from otk.sets._support import physiology_diagrams as hd
from otk.sets._support import plant_diagrams as fd
from otk.sets._support import process_diagrams as pd
from otk.sets._support import reproduction_diagrams as rd
from otk.sets._support import tissue_diagrams as td
from otk.sets._support import transport_diagrams as wd
from otk.sets.biology.olympiad import posn2560 as sets

NUMBERS = tuple(range(1, 131))
WAVE_2 = (*pd.CELL_JUNCTIONS, *pd.RESPIRATION_MAPS, *pd.POLYMER_PANELS, *pd.STEROID_PANELS,
          *pd.TRANSPORT_PANELS, *pd.INHERITANCE_CROSSES, *pd.POLYGENE_BARS)
WAVE_3 = (*hd.GASTRIC_GLANDS, *hd.FLOW_CURVES, *hd.CO2_PLATES, *hd.HEART_VALVES,
          *hd.CLOTTING_PLATES, *hd.SPUN_BLOOD, *hd.GLUCOSE_CURVES, *hd.CIRCULATION_MAP)
WAVE_4 = (*fd.MOVEMENT_PANELS, *fd.HORMONE_MAPS, *fd.STOMA_CHANGES, *fd.LIFE_CYCLES,
          *fd.WOOD_SECTIONS, *fd.SECTION_PANELS, *fd.EMBRYO_SACS, *fd.FRUIT_SECTIONS)
WAVE_5 = (*nd.SPIKES, *nd.SYNAPSES, *nd.NEURAL_TUBES, *nd.NERVOUS_PANELS, *nd.BRAIN_SECTIONS,
          *nd.BRAIN_PANELS, *nd.SPIN_GRAPHS, *nd.COCHLEAS, *nd.EYES, *nd.EARS)
WAVE_6 = (*vd.ROCK_LAYERS, *vd.CELL_PANELS, *vd.PROTIST_PANELS, *vd.FUNGUS_PANELS,
          *vd.SPORE_PLANT_PANELS, *vd.ARTHROPOD_PANELS, *vd.ANIMAL_TREES, *vd.TRAIT_TREES)
WAVE_7 = (*bd.URINE_PLATES, *bd.NEPHRONS, *bd.BUFFER_MAPS, *bd.COLD_MAPS, *bd.BLOOD_GRAPHS,
          *gd.DNA_LADDERS, *gd.FORKS, *gd.TEMPLATES, *gd.TRANSLATION_PANELS, *gd.CLONING_PLATES)
WAVE_8 = (*td.ROOT_PLATES, *td.WALL_PANELS, *td.STEM_SECTORS, *td.ORGAN_PANELS, *td.PHLOEM_PLATES,
          *ld.CHLOROPLASTS, *ld.LIGHT_GRAPHS, *ld.SPECTRUM_GRAPHS, *ld.SUGAR_ROUTES, *ld.LEAF_PAIRS)
WAVE_9 = (*wd.SAP_PLATES, *wd.NUTRIENT_PANELS, *wd.WATER_LOSS_GRAPHS, *wd.ONION_PANELS, *wd.POTATO_PANELS,
          *rd.OVARY_PLATES, *rd.HORMONE_GRAPHS, *rd.TUBULE_PLATES, *rd.GONAD_PLATES, *rd.SPERM_CELL_PANELS)
WAVE_10 = (*embryo.BLASTULA_PANELS, *embryo.EGG_PLATES, *embryo.LAYER_PLATES, *embryo.PLACENTA_PLATES, *embryo.STAGE_PANELS,
           *yd.SPECIES_PANELS, *yd.AGE_PANELS, *yd.GROWTH_GRAPHS, *yd.WATER_CYCLES, *yd.PYRAMID_PANELS)
WAVE_11 = (*surroundings.CLIMATE_PANELS, *surroundings.POND_PANELS, *surroundings.HAEMOGLOBIN_PANELS,
           *surroundings.SHIVER_PLATES, *surroundings.BEHAVIOUR_PANELS, *peas.CROSS_PLATES,
           *peas.POLLINATION_PANELS, *peas.SQUARE_PANELS, *peas.TRAY_PANELS, *peas.PEN_PANELS)
WAVE_12 = (*heirs.POLLEN_PANELS, *heirs.GENE_PLACE_PLATES, *heirs.ALLELE_PANELS, *heirs.DOMINANCE_PANELS,
           *heirs.BLOOD_PANELS, *evo.ROCK_PANELS, *evo.CHROMOSOME_PANELS, *evo.EVIDENCE_PANELS,
           *evo.BILL_PANELS, *evo.DRIFT_PANELS)
WAVE_13 = (*glands.ROUTE_PANELS, *glands.TARGET_PLATES, *glands.GLAND_PLATES, *glands.CORTISOL_PANELS,
           *glands.REMOVAL_PANELS, *glands.HEIGHT_GRAPHS, *motion.MUSCLE_PLATES, *motion.CILIUM_PLATES,
           *motion.MOVER_PANELS, *motion.SCENT_PANELS)
SPECS = {spec.asset_id: spec for spec in (
    *WAVE_2, *WAVE_3, *WAVE_4, *WAVE_5, *WAVE_6, *WAVE_7, *WAVE_8, *WAVE_9, *WAVE_10, *WAVE_11, *WAVE_12, *WAVE_13, *cd.ANIMAL_CELLS, *cd.PLANT_CELLS, *cd.MEIOSIS_PANELS, *cd.ATP_ORGANELLES,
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
    sodium, potassium = solver(41).OPEN["potassium leaves"]
    assert sodium < potassium                          # ข potassium open, sodium shut
    assert {solver(42).solve(ion=i)[0] for i in ("Na⁺", "Cl⁻")} == {
        "depolarization", "hyperpolarization"}         # ง either
    assert solver(43).FROM["medulla"] == "hindbrain"   # ก
    assert solver(44).FACTS["squid"][0]                # ก a centre with large ganglia
    assert solver(45).DOES["coordinates movement"] == "cerebellum"                       # ก
    shares = [nd.BRAIN_SHARES[a] for a in ("fish", "frog", "bird", "mammal")]
    assert [s[0] for s in shares] == sorted(s[0] for s in shares) and shares[-1][3] < shares[0][3]  # ข
    assert solver(47).MOMENT["fluid still moving"] == "stopped"                          # ง
    assert solver(48).check(tone=12000) == 1           # ก high sound at the start
    assert solver(49).ANSWER == ("concave", "back")    # ข onto the retina
    assert solver(50).DOES["strengthens"] == "ossicles"                                  # ข
    assert solver(51).FIRST["mammals"] == "Triassic"   # ข
    assert solver(52).CELL[True, False] == "cyanobacterium"                              # ค
    assert solver(53).ANSWER == (70, 80)               # ก
    assert solver(54).WAY["exchanges genes"] == "conjugation"                            # ค
    assert solver(55).FACTS["chytrid"][0]              # ก
    assert solver(56).FACTS["lycophyte"][1] == "one vein"                                # ข
    assert solver(57).ANSWER == 3                      # ค
    assert solver(58).ANSWER == 2                      # ข sea squirt
    assert solver(59).LEGS["centipede"][0] == 1        # ข a centipede, recast
    assert "Bird" in solver(60).HAVE["feathers"]       # ข birds, recast
    assert not solver(61).FACTS["excretion"][2]        # ก excretion as printed is a result
    assert solver(62).PLACE["aldosterone"] == "distal"                                   # ค
    assert {f[0] for f in solver(63).FACTS.values()} == {"lungs", "red cell", "kidney"}  # ข
    assert {"thyroxine", "epinephrine", "norepinephrine"} < {f[0] for f in solver(64).FACTS.values()}  # ง
    assert solver(65).CAUSE["vomiting"] == ("base", 1) and solver(65).CAUSE["diarrhoea"] == ("base", -1)  # ง
    assert {"phosphate", "sugar", "base"} < set(solver(66).FACTS)                        # ง none wrong
    assert solver(67).ENZYME["adds nucleotides"] == "polymerase"                         # ข
    assert solver(68).ANSWER == "AUGGCU"               # ง
    assert solver(69).ORDER[0] == "small_subunit"      # ข
    assert solver(70).ANSWER == 2                      # ก joining plasmid and gene
    assert solver(71).FACTS["apical_meristem"][1] == "length"                            # ง
    assert solver(72).FACTS["collenchyma"][0] is False and solver(72).FACTS["vessel"][0]  # ง
    assert solver(73).PART["least strength"] == "pith"                                   # ค parenchyma
    assert [o for o, parts in solver(74).FACTS.items() if "cortex" in parts] == ["stem"]  # ก
    assert solver(75).CELL["not in phloem"] == "vessel"                                  # ค
    assert [f for f, (start, _) in solver(76).FACTS.items() if start == "thylakoid"] == ["oxygen", "carriers"]  # ง
    assert max(ld.LIGHT_CURVES, key=lambda p: ld.light_rate(p, 2000)) == "sugarcane"     # ก
    assert solver(78).CURVE["never zero"] == "action"  # ข visible light is used
    assert solver(79).FACTS["starch"][1] == "stroma"   # ค
    assert solver(80).ANSWER == ("A", "more")          # ข carotenoids in the sun
    assert solver(81).STEP["pushed by pressure"] == "flow"                               # ง pressure, not sugar itself
    assert solver(82).FACTS["sulfur"][0] is False and solver(82).FACTS["nitrogen"][0]    # ง
    assert max(wd.WATER_LOSS, key=lambda p: wd.water_loss(p, 13)) == "windy_tree"        # ง
    assert wd.ONION_BATHS["dilute"] < wd.CELL_SAP and wd.protoplast_share("dilute") == 1  # ข hypotonic
    assert wd.potato_mass("water") > 5                                                   # ข
    assert [p for p, (_, after, _) in solver(86).FACTS.items() if after] == ["luteum", "albicans"]  # ค 3 and 4
    assert solver(87).CURVE["early progesterone"] == "luteal"                            # ค corpus luteum
    assert solver(88).CELL["mitosis"] == "spermatogonium"                                # ข
    assert (solver(89).PART["testosterone"], solver(89).PART["estrogen"]) == ("leydig", "granulosa")  # ค
    assert [c for c, (has_y, *_) in solver(90).FACTS.items() if not has_y] == ["secondary_x", "spermatid_x"]  # ก
    assert solver(91).ANIMAL["inner cell mass"] == "mouse"                               # ง
    assert solver(92).MEMBRANE["gas and uric acid"] == "allantois"                       # ค
    assert solver(93).FACTS["notochord"][0] == solver(93).FACTS["kidney_tissue"][0]      # ก
    assert {solver(94).PART["brings food and oxygen"], solver(94).PART["takes waste away"]} == {
        "umbilical_vein", "umbilical_artery"}                                            # ง food, gases and waste
    assert [s for s, (*_, layers) in solver(95).FACTS.items() if layers] == ["gastrula"]  # ค
    assert solver(96).FACTS["nodules"] == (1, 1)                                         # ก
    assert all(abs(sum(map(sum, groups)) - 100) < 0.01 for groups in yd.AGE_GROUPS.values())  # ข age structure
    assert 0 < solver(98).FACTS["slowing"][1] < solver(98).FACTS["fastest"][1]           # ข
    assert solver(99).STEP["by living things"] == "transpiration"                        # ง
    assert solver(100).FACTS["plankton_mass"][1] is False and solver(100).FACTS["energy"][1]  # ง
    assert all(len(warmth) == len(rain) == 12 for warmth, rain in surroundings.CLIMATES.values())  # ค
    assert solver(102).POND["high BOD, low DO"] == "rotting"                             # ข
    assert solver(103).FACTS["monoxide"] == ("CO", True)                                 # ข
    assert solver(104).PART["first"] == "skin"                                           # ค
    assert [s for s, (learned, *_) in solver(105).FACTS.items() if not learned] == ["web"]  # ข
    assert solver(106).FACTS["white_grandchild"] == ("F2", "aa")                         # ข
    assert solver(107).FACTS["cut_anthers"][0] == 1                                      # ค two forms, not more
    assert solver(108).FACTS["one_gene"] == (1, False)                                   # ก
    assert solver(109).FACTS["three_to_one"] == [12, 4]                                  # ข
    assert solver(110).FACTS["one_of_each"] == (2, True, True)                           # ข
    assert len(peas.gametes("AABbCcDdEE")) == 8                                          # ค
    assert solver(112).PLACE["follows Mendel"] == "nucleus"                              # ค
    assert solver(113).FACTS["three_alleles"] == (1, 3)                                  # ข
    assert heirs.HYBRIDS["blended"] not in ("red", "white")                              # ก
    assert len(set("".join(heirs.BLOOD_GROUPS.values()))) == 3                           # ข
    assert solver(116).FACTS["cemented"] == (True, 1)                                    # ค a soluble salt is no cement
    assert solver(117).FACTS["inversion"][1] == solver(117).FACTS["inversion"][2]        # ง happens without a mutagen
    assert solver(118).FACTS["two_wings"][:2] == (True, False)                           # ข a steady molecular clock
    assert solver(119).BILL["cracks seeds"] == "cone"                                    # ก that was Lamarck
    assert evo.drift("fixed")[0] == 0.6 and evo.drift("fixed")[-1] == 1                  # ข
    assert solver(121).FACTS["synapse"] == (True, False)                                 # ง
    assert solver(121).FACTS["neurohormone"] == (True, True)
    assert solver(122).FACTS["skin"] is None                                             # ข
    assert solver(123).GLAND["weak and swollen"] == "thyroid"                            # ก
    assert all(solver(124).FACTS[case][1] == 1 for case in ("adrenal_tumour", "pituitary_tumour"))  # ค
    assert solver(125).FACTS["parathyroid"] == ("Ca²⁺", False, True)                     # ข
    assert solver(126).CURVE["dwarfism"] == "lacks_sth"                                  # ง
    assert solver(127).FACTS["reticulum"][1] == "calcium"                                # ค
    assert solver(128).FACTS["dynein_arm"][1] == 2 * solver(128).FACTS["outer_doublet"][1]  # ข cilia
    assert solver(129).ANIMAL["fast both ways"] == "squid"                               # ง
    assert [s for s, (same, _) in solver(130).FACTS.items() if not same] == ["flower_scent"]  # ก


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
        elif n in (21, 25, 26, 28, 31, 35, 36, 38, 39, 41, 44, 45, 47, 50,
                   54, 55, 56, 59, 61, 62, 63, 64, 65, 66, 67, 69, 70,
                   71, 72, 73, 74, 75, 76, 77, 78, 79,
                   81, 82, 83, 84, 85, 86, 87, 88, 89, 90,
                   91, 92, 93, 94, 95, 96, 97, 98, 99, 100,
                   101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
                   111, 112, 113, 114, 115, 116, 117, 118, 119, 120,
                   121, 122, 123, 124, 125, 126, 127, 128, 129, 130):
            words, key = {21: (sets.GASTRIC_STEMS, "case"), 25: (sets.CO2_STEMS, "fact"),
                          26: (sets.LEAK_STEMS, "effect"), 28: (sets.CLOTTING_STEMS, "role"),
                          31: (sets.MOVEMENT_STEMS, "case"), 35: (sets.CYCLE_STEMS, "case"),
                          36: (sets.WOOD_STEMS, "case"), 38: (sets.SAC_STEMS, "case"),
                          39: (sets.FRUIT_STEMS, "origin"), 41: (sets.SPIKE_STEMS, "case"),
                          44: (sets.SYSTEM_STEMS, "case"), 45: (sets.BRAIN_STEMS, "job"),
                          47: (sets.SPIN_STEMS, "case"), 50: (sets.EAR_STEMS, "job"),
                          54: (sets.WAY_STEMS, "case"), 55: (sets.FUNGUS_STEMS, "case"),
                          56: (sets.SPORE_PLANT_STEMS, "case"),
                          59: (sets.ARTHROPOD_STEMS, "case"),
                          61: (sets.URINE_STEMS, "case"), 62: (sets.NEPHRON_STEMS, "case"),
                          63: (sets.BUFFER_STEMS, "case"), 64: (sets.COLD_STEMS, "case"),
                          65: (sets.ILLNESS_STEMS, "case"), 66: (sets.DNA_STEMS, "case"),
                          67: (sets.FORK_STEMS, "case"), 69: (sets.TURN_STEMS, "turn"),
                          70: (sets.CLONING_STEMS, "case"),
                          71: (sets.ROOT_STEMS, "case"), 72: (sets.WALL_STEMS, "case"),
                          73: (sets.STRENGTH_STEMS, "case"), 74: (sets.ORGAN_STEMS, "case"),
                          75: (sets.PHLOEM_STEMS, "case"), 76: (sets.CHLOROPLAST_STEMS, "case"),
                          77: (sets.LIGHT_STEMS, "case"), 78: (sets.SPECTRUM_STEMS, "case"),
                          79: (sets.SUGAR_STEMS, "case"),
                          81: (sets.SAP_STEMS, "case"), 82: (sets.NUTRIENT_STEMS, "case"),
                          83: (sets.WATER_LOSS_STEMS, "case"), 84: (sets.ONION_STEMS, "case"),
                          85: (sets.POTATO_STEMS, "case"), 86: (sets.OVARY_STEMS, "case"),
                          87: (sets.PREGNANCY_STEMS, "case"), 88: (sets.SPERM_STEMS, "case"),
                          89: (sets.GONAD_STEMS, "case"), 90: (sets.CHROMOSOME_STEMS, "case"),
                          91: (sets.BLASTULA_STEMS, "case"), 92: (sets.EGG_STEMS, "case"),
                          93: (sets.LAYER_STEMS, "case"), 94: (sets.PLACENTA_STEMS, "case"),
                          95: (sets.STAGE_STEMS, "case"), 96: (sets.PAIR_STEMS, "case"),
                          97: (sets.AGE_STEMS, "case"), 98: (sets.GROWTH_STEMS, "case"),
                          99: (sets.WATER_STEMS, "case"), 100: (sets.PYRAMID_STEMS, "case"),
                          101: (sets.CLIMATE_STEMS, "case"), 102: (sets.POND_STEMS, "case"),
                          103: (sets.GAS_STEMS, "case"), 104: (sets.SHIVER_STEMS, "case"),
                          105: (sets.BEHAVIOUR_STEMS, "case"), 106: (sets.PEA_STEMS, "case"),
                          107: (sets.POLLINATION_STEMS, "case"), 108: (sets.SQUARE_STEMS, "case"),
                          109: (sets.TRAY_STEMS, "case"), 110: (sets.PEN_STEMS, "case"),
                          111: (sets.POLLEN_STEMS, "case"), 112: (sets.PLACE_STEMS, "case"),
                          113: (sets.ALLELE_STEMS, "case"), 114: (sets.DOMINANCE_STEMS, "case"),
                          115: (sets.BLOOD_STEMS, "case"), 116: (sets.CEMENT_STEMS, "case"),
                          117: (sets.CHANGE_STEMS, "case"), 118: (sets.EVIDENCE_STEMS, "case"),
                          119: (sets.BILL_STEMS, "case"), 120: (sets.DRIFT_STEMS, "case"),
                          121: (sets.ROUTE_STEMS, "case"), 122: (sets.TARGET_STEMS, "case"),
                          123: (sets.GLAND_STEMS, "case"), 124: (sets.CORTISOL_STEMS, "case"),
                          125: (sets.REMOVAL_STEMS, "case"), 126: (sets.HEIGHT_STEMS, "case"),
                          127: (sets.MUSCLE_STEMS, "case"), 128: (sets.CILIUM_STEMS, "case"),
                          129: (sets.MOVER_STEMS, "case"), 130: (sets.SCENT_STEMS, "case")}[n]
            asked = [k for k, w in words.items() if stem.endswith(w)]
            assert len(asked) == 1
            shown = {47: "จุด", **dict.fromkeys((31, 44, 54, 55, 56, 59, 69, 72, 74,
                                                    82, 84, 85, 90,
                                                    91, 95, 96, 97, 100, 101, 102, 103, 105,
                                                    107, 108, 109, 110, 111, 113, 114, 115, 116,
                                                    117, 118, 119, 120, 121, 124, 125, 129, 130), "ภาพ")}.get(n, "หมายเลข")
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
        elif n == 42:
            name, change = check(ion=spec.ion)
            assert answer == f"{sets.CHANGE_TH[change]} เกิด {name}"
        elif n == 43:
            adult = next(k for k, w in sets.ADULT_TH.items() if stem.endswith("ของ " + w))
            assert answer == f"หมายเลข {check(adult=adult, parts=spec.parts)}"
        elif n == 46:
            assert answer.replace(" → ", "") == check(parts=spec.parts)
        elif n == 48:
            tone = int(re.search(r"เสียง ([\d,]+) Hz ตรงกับ", stem)[1].replace(",", ""))
            assert answer == f"หมายเลข {check(tone=tone, parts=spec.parts)}"
        elif n == 49:
            lens, way = check(focus=spec.focus, retina=nd.RETINA)
            assert answer == f"{sets.LENS_TH[lens]} {sets.MOVES_TH[way]}"
        elif n == 51:
            group = next(k for k, w in sets.FOSSILS_TH.items() if f"ซากดึกดำบรรพ์ของ{w}ที่เก่า" in stem)
            assert answer == f"หมายเลข {check(group=group, parts=spec.parts)}"
        elif n == 52:
            green, nucleus = next(k for k, w in sets.CELL_STEMS.items() if stem.endswith(w))
            assert answer == f"ภาพ {check(chlorophyll=green, nucleus=nucleus, parts=spec.parts)}"
        elif n == 53:
            names = {w: k for k, w in sets.RIBOSOME_TH.items()}
            pairs = [re.match(r"(.+) (\d+)S$", pair).groups() for pair in answer.split(", ")]
            assert tuple(int(size) for _, size in pairs) == check(places=tuple(names[w] for w, _ in pairs))
        elif n == 57:
            names = {w: k for k, w in sets.SPORING_TH.items()}
            trios = tuple(tuple(names[w] for w in c.split(", ")) for c in choices)
            assert answer == choices[check(sets=trios) - 1]
        elif n == 58:
            names = {w: k for k, w in sets.KIN_TH.items()}
            animal = names[re.search(r"ไฟลัมสัตว์ (.+?)มีความสัมพันธ์", stem)[1]]
            assert answer == choices[check(animal=animal, others=tuple(names[c] for c in choices)) - 1]
        elif n == 60:
            trait = next(k for k, w in sets.TRAIT_TH.items() if f"“{w}”" in stem)
            assert answer == f"หมายเลข {check(trait=trait, parts=spec.parts)}"
        elif n == 68:
            strand = int(re.search(r"สายที่ ([23]) จาก", stem)[1])
            assert answer == check(template=spec.bases, strand=strand)
        elif n == 80:
            quality = next(k for k, w in sets.LEAF_TH.items() if w in answer)
            leaf, change = check(quality=quality, parts=spec.parts)
            assert answer.startswith(f"ภาพ {leaf} ") and sets.COMPARED_TH[change] in answer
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
                                       cd.ATP_ORGANELLES, cd.OSMOSIS_GRAPHS, cd.LINKAGE_PAIRS))) + len(
        WAVE_2 + WAVE_3 + WAVE_4 + WAVE_5 + WAVE_6 + WAVE_7 + WAVE_8 + WAVE_9 + WAVE_10 + WAVE_11 + WAVE_12 + WAVE_13)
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
        fd.WOOD_SECTIONS, fd.SECTION_PANELS, fd.EMBRYO_SACS, fd.FRUIT_SECTIONS, nd.SPIKES,
        nd.SYNAPSES, nd.NEURAL_TUBES, nd.NERVOUS_PANELS, nd.BRAIN_SECTIONS, nd.BRAIN_PANELS,
        nd.SPIN_GRAPHS, nd.COCHLEAS, nd.EYES, nd.EARS, vd.ROCK_LAYERS, vd.CELL_PANELS,
        vd.PROTIST_PANELS, vd.FUNGUS_PANELS, vd.SPORE_PLANT_PANELS, vd.ARTHROPOD_PANELS,
        vd.ANIMAL_TREES, vd.TRAIT_TREES, bd.URINE_PLATES, bd.NEPHRONS, bd.BUFFER_MAPS,
        bd.COLD_MAPS, bd.BLOOD_GRAPHS, gd.DNA_LADDERS, gd.FORKS, gd.TEMPLATES,
        gd.TRANSLATION_PANELS, gd.CLONING_PLATES, td.ROOT_PLATES, td.WALL_PANELS,
        td.STEM_SECTORS, td.ORGAN_PANELS, td.PHLOEM_PLATES, ld.CHLOROPLASTS, ld.LIGHT_GRAPHS,
        ld.SPECTRUM_GRAPHS, ld.SUGAR_ROUTES, ld.LEAF_PAIRS, wd.SAP_PLATES, wd.NUTRIENT_PANELS,
        wd.WATER_LOSS_GRAPHS, wd.ONION_PANELS, wd.POTATO_PANELS, rd.OVARY_PLATES, rd.HORMONE_GRAPHS,
        rd.TUBULE_PLATES, rd.GONAD_PLATES, rd.SPERM_CELL_PANELS, embryo.BLASTULA_PANELS, embryo.EGG_PLATES,
        embryo.LAYER_PLATES, embryo.PLACENTA_PLATES, embryo.STAGE_PANELS, yd.SPECIES_PANELS, yd.AGE_PANELS,
        yd.GROWTH_GRAPHS, yd.WATER_CYCLES, yd.PYRAMID_PANELS, surroundings.CLIMATE_PANELS,
        surroundings.POND_PANELS, surroundings.HAEMOGLOBIN_PANELS, surroundings.SHIVER_PLATES,
        surroundings.BEHAVIOUR_PANELS, peas.CROSS_PLATES, peas.POLLINATION_PANELS, peas.SQUARE_PANELS,
        peas.TRAY_PANELS, peas.PEN_PANELS, heirs.POLLEN_PANELS, heirs.GENE_PLACE_PLATES, heirs.ALLELE_PANELS,
        heirs.DOMINANCE_PANELS, heirs.BLOOD_PANELS, evo.ROCK_PANELS, evo.CHROMOSOME_PANELS,
        evo.EVIDENCE_PANELS, evo.BILL_PANELS, evo.DRIFT_PANELS, glands.ROUTE_PANELS, glands.TARGET_PLATES,
        glands.GLAND_PLATES, glands.CORTISOL_PANELS, glands.REMOVAL_PANELS, glands.HEIGHT_GRAPHS,
        motion.MUSCLE_PLATES, motion.CILIUM_PLATES, motion.MOVER_PANELS, motion.SCENT_PANELS))])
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
        assert matplotlib.rcParams["font.family"] == ["sans-serif", "DejaVu Sans"]
        assert matplotlib.rcParams["font.sans-serif"][0] == "Tahoma"


def test_a_worksheet_font_does_not_reach_the_explorer_sheets():
    """A worksheet naming a font this machine lacks must not decide what a later sheet draws in."""
    import matplotlib
    from otk.core.render import pdf
    from otk.core.worksheet import Worksheet
    from otk.tools import explorer_sheet
    from otk.tools.explorer_pdf import thai_font

    def width():
        explorer_sheet._use_font(thai_font())
        pdf._text_w.cache_clear()
        return pdf._text_w("ปริมาณสารสัมพันธ์", 10, thai_font())

    try:
        with matplotlib.rc_context():
            before = width()
            pdf._apply_font(Worksheet(generators={"biology.posn2560_q07": 1},
                                      font_family="No Such Font"))
            assert width() == before
    finally:
        pdf._text_w.cache_clear()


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


def test_nerve_plates_place_every_part():
    for places, parts in ((nerve_pictures.SPIKE_MARKS, nd.SPIKE_PHASES),
                          (nerve_pictures.TUBE_BADGES, nd.NEURAL_TUBE),
                          (nerve_pictures.BRAIN_PLACES, nd.BRAIN_PARTS),
                          (nerve_pictures.SPIN_POINTS, nd.SPIN_MOMENTS),
                          (nd.SPOT_PLACES, nd.COCHLEA_SPOTS), (nerve_pictures.EAR_PLACES, nd.EAR_PARTS)):
        assert set(places) == set(parts)
    assert all(sum(shares) == 100 for shares in nd.BRAIN_SHARES.values())
    for phase, ((_, volts), _) in nerve_pictures.SPIKE_MARKS.items():
        assert volts == solver(41).VOLTS[phase]
    for spec in nd.SYNAPSES:
        assert (spec.charge, spec.way) == (solver(42).CHARGE[spec.ion], solver(42).WAY[spec.ion])


def test_diversity_plates_follow_their_data():
    assert set(vd.MARKED_PERIODS) <= {name for name, _, _ in vd.PERIODS}
    assert all(a[2] == b[1] for a, b in zip(vd.PERIODS, vd.PERIODS[1:]))      # no gap between layers
    assert set(solver(58).PHYLUM.values()) == set(vd.leaves(vd.ANIMAL_TREE))
    for tree in (vd.ANIMAL_TREE, vd.VERTEBRATE_TREE):
        places = diversity_pictures.tree_places(tree, 0, 100, 0, 100)
        for node, (x, _) in places.items():
            if not isinstance(node, str):
                assert all(places[part][0] > x for part in node)
    for trait, owners in solver(60).HAVE.items():
        assert set(vd.leaves(vd.TRAIT_CLADES[trait])) == owners


def test_blood_points_obey_the_buffer_equation():
    ph, base = bd.NORMAL
    assert abs(bd.carbonate(ph, 40) - base) < 0.3
    for state, (x, y) in bd.BLOOD_POINTS.items():
        assert (x < 7.35) == state.endswith("acidosis") and (x > 7.45) == state.endswith("alkalosis")
        if state.startswith("respiratory"):            # still on the buffer line through normal
            assert abs(y - (base - bd.BUFFER_SLOPE * (x - ph))) < 0.01


def test_templates_give_four_different_strands():
    assert len({t.bases for t in gd.TEMPLATES}) == 40
    for t in gd.TEMPLATES:
        dna, rna = (solver(68).solve(template=t.bases, strand=n) for n in (2, 3))
        assert len({t.bases, t.bases.replace("T", "U"), dna, rna}) == 4
