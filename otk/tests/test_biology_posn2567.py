"""POSN 2567 biology: solvers against the paper, stems re-read, and the plates' specs."""

from collections import Counter
from importlib import import_module
from itertools import product
from random import Random

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures.registry import diagram_path
from otk.sets._support import mover_diagrams as mover
from otk.sets._support import summons_diagrams as summons
from otk.sets._support import kinship_diagrams as kinship
from otk.sets._support import progeny_diagrams as progeny
from otk.sets._support import meadow_diagrams as meadow
from otk.sets._support import seedbed_diagrams as seedbed
from otk.sets._support import cradle_diagrams as cradle
from otk.sets._support import vapour_diagrams as vapour
from otk.sets._support import harvest_diagrams as harvest
from otk.sets._support import stele_diagrams as stele
from otk.sets._support import branch_diagrams as branch
from otk.sets._support import tubule_diagrams as tubule
from otk.sets._support import microbe_diagrams as microbe
from otk.sets._support import relay_diagrams as relay
from otk.sets._support import origin_diagrams as origin
from otk.sets._support import tropic_diagrams as tropic
from otk.sets._support import heirs_diagrams as heirs
from otk.sets._support import intake_diagrams as intake
from otk.sets._support import carbon_diagrams as carbon
from otk.sets._support import onset_diagrams as onset
from otk.sets.biology.olympiad import posn2567 as sets

NUMBERS = tuple(range(1, 101))
FAMILIES = (carbon.ROAD_PLATES, carbon.ACID_PANELS, carbon.LEDGER_PANELS,
            carbon.CHANGE_PLATES, carbon.POLYMER_PANELS, onset.DIVIDING_PANELS,
            onset.ORGANELLE_PANELS, onset.CHROMOSOME_PANELS, onset.BOND_PANELS,
            onset.ROUTE_PANELS,
            heirs.WHEAT_PANELS, heirs.SIGHT_PANELS, heirs.GOUT_PANELS,
            heirs.FAMILY_PANELS, heirs.ANTIGEN_PANELS, intake.WALL_PANELS,
            intake.INSECT_GUT_PLATES, intake.ORGAN_PLATES, intake.GAS_PANELS,
            intake.LUNG_PLATES,
            origin.FLOWER_PANELS, origin.GRAIN_PLATES, origin.FRUIT_PANELS,
            origin.GENERATION_PANELS, origin.BRAIN_PLATES, tropic.UPTAKE_PANELS,
            tropic.TRAP_PANELS, tropic.CUTTING_PANELS, tropic.DAY_PANELS,
            tropic.TEAM_PANELS,
            microbe.PAPILLA_PANELS, microbe.TRIGGER_PANELS, microbe.AGENT_PANELS,
            microbe.PROTIST_PANELS, microbe.FUNGUS_PANELS, relay.SYNAPSE_PANELS,
            relay.SOURCE_PLATES, relay.PLAN_PANELS, relay.MESSENGER_PANELS,
            relay.CONE_PLATES,
            branch.VASCULAR_PANELS, branch.OPENING_PANELS, branch.SECTION_PANELS,
            branch.WASTE_PANELS, branch.STEP_PANELS, tubule.TAKEN_BACK_PANELS,
            tubule.THIRST_PLATES, tubule.ION_PANELS, tubule.FORK_PLATES,
            tubule.MESSAGE_PLATES,
            harvest.TRAFFIC_PLATES, harvest.HOUR_PANELS, harvest.IODINE_PANELS,
            harvest.POINT_PLATES, harvest.SAP_PANELS, stele.MUTANT_PANELS,
            stele.STEM_PLATES, stele.LEAF_AND_BARK_PLATES, stele.ORIGIN_PANELS,
            stele.CONDUCTOR_PANELS,
            cradle.SET_PANELS, cradle.WEEK_PANELS, cradle.EGG_PLATES,
            cradle.WOMB_PLATES, cradle.EARLY_PANELS, vapour.PRESSURE_PANELS,
            vapour.PORE_PANELS, vapour.WEATHER_PANELS, vapour.CYCLE_PLATES,
            vapour.PROFILE_PANELS,
            meadow.GROWTH_POINT_PLATES, meadow.BUDGET_PANELS, meadow.COHORT_PANELS,
            meadow.DESERT_PANELS, meadow.BURROW_PANELS, seedbed.LAYER_PANELS,
            seedbed.NITROGEN_PLATES, seedbed.CLIMATE_PLATES, seedbed.WHY_PANELS,
            seedbed.CROSS_PANELS,
            kinship.GENE_PANELS, kinship.PARENT_PANELS, kinship.BLOOD_PANELS,
            kinship.ISLAND_PANELS, kinship.POOL_PANELS, progeny.IDEA_PANELS,
            progeny.GAMETE_PANELS, progeny.LOBE_PANELS, progeny.FLOWER_CROSS_PANELS,
            progeny.RABBIT_PANELS,
            mover.ROW_PLATES, mover.RECESSIVE_PANELS, mover.MUSCLE_PLATES,
            mover.SOFT_PANELS, mover.JOINT_PANELS, summons.TARGET_PANELS,
            summons.SETOFF_PANELS, summons.TEST_PANELS, summons.LIVER_PANELS,
            summons.ORGAN_PANELS)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: The stems each question's cases use.
PANEL_STEMS = {1: sets.DIVIDING_STEMS, 2: sets.ORGANELLE_STEMS, 3: sets.ROAD_STEMS,
               4: sets.ACID_STEMS, 5: sets.LEDGER_STEMS, 6: sets.AMINO_CHANGE_STEMS,
               7: sets.PAIRED_STEMS, 8: sets.BOND_STEMS, 9: sets.POLYMER_STEMS,
               10: sets.ROUTE_STEMS,
               11: sets.WHEAT_STEMS, 12: sets.SIGHT_STEMS, 13: sets.GOUT_STEMS,
               14: sets.FAMILY_STEMS, 15: sets.WALL_STEMS, 16: sets.INSECT_GUT_STEMS,
               17: sets.ORGAN_STEMS, 18: sets.GAS_STEMS, 19: sets.ANTIGEN_STEMS,
               20: sets.LUNG_STEMS,
               21: sets.UPTAKE_STEMS, 22: sets.TRAP_STEMS, 23: sets.CUTTING_STEMS,
               24: sets.DAY_STEMS, 25: sets.TEAM_STEMS, 26: sets.FLOWER_STEMS,
               27: sets.GRAIN_STEMS, 28: sets.FRUIT_STEMS, 29: sets.GENERATION_STEMS,
               30: sets.BRAIN_STEMS,
               31: sets.SYNAPSE_STEMS, 32: sets.SOURCE_STEMS, 33: sets.PLAN_STEMS,
               34: sets.MESSENGER_STEMS, 35: sets.CONE_STEMS, 36: sets.PAPILLA_STEMS,
               37: sets.TRIGGER_STEMS, 38: sets.AGENT_STEMS, 39: sets.PROTIST_STEMS,
               40: sets.FUNGUS_STEMS,
               41: sets.VASCULAR_STEMS, 42: sets.OPENING_STEMS, 43: sets.SECTION_STEMS,
               44: sets.WASTE_STEMS, 45: sets.TAKEN_BACK_STEMS, 46: sets.THIRST_STEMS,
               47: sets.ION_STEMS, 48: sets.FORK_STEMS, 49: sets.MESSAGE_STEMS,
               50: sets.STEP_STEMS,
               51: sets.MUTANT_STEMS, 52: sets.STEM_STEMS, 53: sets.LEAF_AND_BARK_STEMS,
               54: sets.ORIGIN_STEMS, 55: sets.CONDUCTOR_STEMS, 56: sets.TRAFFIC_STEMS,
               57: sets.HOUR_STEMS, 58: sets.IODINE_STEMS, 59: sets.POINT_STEMS,
               60: sets.SAP_STEMS,
               61: sets.PRESSURE_STEMS, 62: sets.PORE_STEMS, 63: sets.WEATHER_STEMS,
               64: sets.SET_STEMS, 65: sets.CYCLE_STEMS, 66: sets.PROFILE_STEMS,
               67: sets.WEEK_STEMS, 68: sets.EGG_STEMS, 69: sets.WOMB_STEMS,
               70: sets.EARLY_STEMS,
               71: sets.LAYER_STEMS, 72: sets.GROWTH_POINT_STEMS, 73: sets.BUDGET_STEMS,
               74: sets.COHORT_STEMS, 75: sets.DESERT_STEMS, 76: sets.NITROGEN_STEMS,
               77: sets.CLIMATE_STEMS, 78: sets.BURROW_STEMS, 79: sets.WHY_STEMS,
               80: sets.CROSS_STEMS,
               81: sets.IDEA_STEMS, 82: sets.GAMETE_STEMS, 83: sets.LOBE_STEMS,
               84: sets.GENE_STEMS, 85: sets.PARENT_STEMS, 86: sets.FLOWER_CROSS_STEMS,
               87: sets.RABBIT_STEMS, 88: sets.BLOOD_STEMS, 89: sets.ISLAND_STEMS,
               90: sets.POOL_STEMS,
               91: sets.ROW_STEMS, 92: sets.RECESSIVE_STEMS, 93: sets.TARGET_STEMS,
               94: sets.SETOFF_STEMS, 95: sets.TEST_STEMS, 96: sets.LIVER_STEMS,
               97: sets.ALTITUDE_STEMS, 98: sets.MUSCLE_STEMS, 99: sets.SOFT_STEMS,
               100: sets.JOINT_STEMS}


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
    assert shown(11) == "three_pairs"  # ก
    assert shown(12) == "pure_mother"  # ง
    assert shown(13) == "both_mixed"  # ง
    assert shown(14) == "male_only"  # ก
    assert shown(15) == "painkiller"  # ก
    assert shown(16) == "proventriculus"  # ก
    assert shown(17) == "liver"  # ง
    assert shown(18) == "running"  # ข
    assert shown(19) == "ab"  # ค
    assert shown(20) == "arriving"  # ข
    assert solver(11).paper() == ["ก"]
    assert solver(13).paper() == ["ง"]
    assert solver(14).paper() == ["ก"]
    assert solver(17).paper() == ["ง"]
    assert solver(20).paper() == ["ข"]
    assert shown(21) == "fat_vitamin"  # ข
    assert shown(22) == "one_touch"  # ค
    assert shown(23) == "rooting"  # ข
    assert shown(24) == "tobacco_short"  # ข
    assert shown(25) == "stretching"  # ข
    assert shown(26) == "jatropha_male"  # ข
    assert shown(27) == "endosperm"  # ข
    assert shown(28) == "mango"  # ก
    assert shown(29) == "moss"  # ก
    assert shown(30) == "thalamus"  # ข
    assert shown(31) == "botulinum"  # ง
    assert shown(32) == "substantia_nigra"  # ข
    assert shown(33) == "planaria"  # ค
    assert shown(34) == "transmitter"  # ค
    assert shown(35) == "rod"  # ง
    assert shown(36) == "filiform"  # ง
    assert shown(37) == "hair_cell"  # ก
    assert shown(38) == "bacterium"  # ก
    assert shown(39) == "giardia"  # ข
    assert shown(40) == "chytrid"  # ข
    assert solver(39).paper() == ["ข"]
    for number, parts in ((1, onset.DIVIDING), (2, onset.ORGANELLES), (3, carbon.ROAD), (6, carbon.CHANGES), (8, onset.BONDS), (9, carbon.POLYMERS)):
        assert tuple(solver(number).FACTS) == parts


def test_the_heirs_and_intake_plates_draw_what_the_solvers_say():
    pairs = lambda genes: [genes[i:i + 2] for i in range(0, 6, 2)]  # noqa: E731
    for name, (one, two) in heirs.WHEAT_CROSSES.items():
        found = Counter(sum(allele.isupper() for allele in egg + pollen) for egg in product(*pairs(one)) for pollen in product(*pairs(two)))
        shares = [found[red] / found.total() for red in range(7)]
        assert shares == [count / sum(heirs.WHEAT[name]) for count in heirs.WHEAT[name]]
        assert solver(11).FACTS[name] == heirs.WHEAT[name]
    for name, (mother, father) in heirs.SIGHT.items():
        found = (mother.count("b") / 2, mother.count("b") / 2 * (father == "b"),
                 sum(sorted(egg + father) == ["B", "b"] for egg in mother) / 2)
        assert solver(12).FACTS[name] == found
    for name, (mother, father) in heirs.GOUT.items():
        children = [a + b for a in mother for b in father]
        assert solver(13).FACTS[name] == (sum("G" in child for child in children), children.count("GG"))
    assert all(solver(14).FACTS[name] == heirs.family_traits(name) for name in heirs.FAMILIES)
    assert solver(15).FACTS == intake.WALLS
    assert solver(18).FACTS == intake.GASES
    assert solver(19).FACTS == heirs.ANTIGENS
    for number, parts in ((14, tuple(heirs.FAMILIES)), (16, intake.INSECT_GUT), (17, intake.ORGANS), (20, intake.LUNG)):
        assert tuple(solver(number).FACTS) == parts


def test_the_origin_and_tropic_plates_draw_what_the_solvers_say():
    assert solver(21).FACTS == tropic.UPTAKE
    assert solver(22).FACTS == tropic.TRAPS
    assert solver(23).FACTS == tropic.CUTTINGS
    assert solver(24).FACTS == tropic.DAYS
    assert solver(25).FACTS == tropic.TEAMS
    assert solver(26).FACTS == origin.FLOWERS
    assert solver(28).FACTS == origin.FRUITS
    assert solver(29).FACTS == origin.GENERATIONS
    assert tuple(solver(27).FACTS) == origin.GRAIN
    assert tuple(solver(30).FACTS) == origin.BRAIN
    for kind, hours, flowering in tropic.DAYS.values():        # tobacco wants short days, henbane long
        assert flowering == ((hours < tropic.CRITICAL_HOURS) == (kind == "tobacco"))


def test_the_microbe_and_relay_plates_draw_what_the_solvers_say():
    assert solver(31).FACTS == relay.SYNAPSES
    assert solver(33).FACTS == relay.PLANS
    assert solver(34).FACTS == relay.MESSENGERS
    assert solver(35).FACTS == relay.CONES
    assert solver(36).FACTS == microbe.PAPILLAE
    assert solver(37).FACTS == microbe.TRIGGERS
    assert solver(38).FACTS == microbe.AGENTS
    assert solver(39).FACTS == microbe.PROTISTS
    assert solver(40).FACTS == microbe.FUNGI
    assert shown(41) == "fern"  # ง
    assert shown(42) == "mouth_first"  # ค
    assert shown(43) == "lamprey"  # ง
    assert shown(44) == "gill"  # ง
    assert shown(45) == "bicarbonate"  # ง
    assert shown(46) == "sensor"  # ค
    assert shown(47) == "acid_day"  # ค
    assert shown(48) == "primer"  # ข
    assert shown(49) == "ribosome"  # ค
    assert shown(50) == "cut"  # ง
    assert solver(50).paper() == ["ง"]
    assert tuple(solver(32).FACTS) == relay.SOURCES


def test_the_branch_and_tubule_plates_draw_what_the_solvers_say():
    plain = str.maketrans("⁺⁻₃₄", "+-34")
    assert solver(41).FACTS == branch.VASCULAR
    assert solver(42).FACTS == branch.OPENINGS
    assert solver(43).FACTS == branch.SECTIONS
    assert solver(44).FACTS == branch.WASTE
    assert solver(45).FACTS == tubule.TAKEN_BACK
    assert solver(47).FACTS == {name: tuple(ion and ion.translate(plain) for ion in ions) for name, ions in tubule.ION_TRAFFIC.items()}
    assert solver(50).FACTS == branch.STEPS
    assert shown(51) == "silent"  # ข
    assert shown(52) == "collenchyma"  # ง
    assert shown(53) == "phelloderm"  # ก
    assert shown(54) == "root_hair"  # ค
    assert shown(55) == "sieve_tube"  # ง
    assert shown(56) == "splitting"  # ก
    assert shown(57) == "bean"  # ง
    assert shown(58) == "young_tip"  # ค
    assert shown(59) == "c4_high"  # ค
    assert shown(60) == "phloem"  # ข
    assert solver(52).paper() == ["ง"]
    assert solver(58).paper() == ["ค"]
    for number, parts in ((46, tubule.THIRST), (48, tubule.FORK), (49, tubule.MESSAGE)):
        assert tuple(solver(number).FACTS) == parts


def test_the_harvest_and_stele_plates_draw_what_the_solvers_say():
    for name, (message, _) in stele.MUTANTS.items():
        assert solver(51).FACTS[name] == stele.peptide(message)
    assert solver(54).FACTS == stele.ORIGINS
    assert solver(55).FACTS == stele.CONDUCTORS
    for name, values in harvest.HOURS.items():                 # one value every two hours from midnight
        day, night = sum(values[3:10]), sum(values[:3]) + sum(values[10:])
        assert solver(57).FACTS[name] == (day > 20, night > 0, max(values))
    assert solver(58).FACTS == harvest.IODINE
    assert solver(59).FACTS == harvest.POINTS
    assert solver(60).FACTS == harvest.SAPS
    assert shown(61) == "xylem_noon"  # ง
    assert shown(62) == "open"  # ก
    assert shown(63) == "noon_sun"  # ข
    assert shown(64) == "polar_body"  # ค
    assert shown(65) == "progesterone"  # ข
    assert shown(66) == "pregnant"  # ค
    assert shown(67) == "blastocyst"  # ข
    assert shown(68) == "amnion"  # ก
    assert shown(69) == "chorion"  # ก
    assert shown(70) == "gastrula"  # ค
    assert solver(63).paper() == ["ข"]
    slope = {name: harvest.rate(kind, ppm + 10) - harvest.rate(kind, ppm) for name, (kind, ppm) in harvest.POINTS.items()}
    assert min(slope, key=slope.get) == "c4_high" and max(slope, key=slope.get) == "c3_low"
    assert harvest.rate("C4", 320) > harvest.rate("C3", 320) and harvest.rate("C3", 700) > harvest.rate("C4", 700)
    for number, parts in ((52, stele.STEM), (53, stele.LEAF_AND_BARK), (56, harvest.TRAFFIC)):
        assert tuple(solver(number).FACTS) == parts


def test_the_cradle_and_vapour_plates_draw_what_the_solvers_say():
    assert solver(61).FACTS == vapour.PRESSURES
    assert solver(62).FACTS == vapour.PORES
    assert solver(63).FACTS == vapour.WEATHER
    assert max(vapour.WEATHER, key=vapour.drying) == "noon_sun" and vapour.drying("drought_cam") == 0
    assert solver(64).FACTS == cradle.SETS
    assert solver(66).FACTS == vapour.PROFILES
    assert solver(67).FACTS == cradle.WEEK
    assert solver(70).FACTS == cradle.STEPS
    assert shown(71) == "mast_cell"  # ง
    assert shown(72) == "late"  # ง
    assert shown(73) == "snake"  # ก
    assert shown(74) == "elephant"  # ก
    assert shown(75) == "cactus"  # ค
    assert shown(76) == "fixing"  # ค
    assert shown(77) == "tundra"  # ข
    assert shown(78) == "sparse"  # ก
    assert shown(79) == "survival"  # ข
    assert shown(80) == "cutting"  # ข
    assert solver(73).paper() == ["ก"]
    assert solver(78).paper() == ["ก"]
    for number, parts in ((65, vapour.CYCLE), (68, cradle.EGG), (69, cradle.WOMB)):
        assert set(solver(number).FACTS) == set(parts)


def test_the_meadow_and_seedbed_plates_draw_what_the_solvers_say():
    assert solver(71).FACTS == seedbed.ORIGINS
    assert solver(72).FACTS == meadow.POINTS
    speed = {name: meadow.size(curve, t + 0.01) - meadow.size(curve, t) for name, (curve, t) in meadow.POINTS.items()}
    assert max(speed, key=speed.get) == "late" and min(speed, key=speed.get) == "full"
    assert abs(meadow.size("limited", 7.08) - meadow.LIMIT / 2) < 0.5
    assert solver(73).FACTS == meadow.BUDGETS and all(sum(parts) == 200 for parts in meadow.BUDGETS.values())
    for name, alive in meadow.COHORTS.items():
        assert solver(74).FACTS[name] == (alive[1], alive[5], alive[9])
        assert list(alive) == sorted(alive, reverse=True)
    assert tuple(solver(75).FACTS) == meadow.DESERT
    assert solver(76).FACTS == seedbed.NITROGEN
    assert solver(77).FACTS == seedbed.CLIMATES
    assert solver(78).FACTS == meadow.BURROWS
    assert [meadow.rabbits(name) for name in meadow.BURROWS] == [0.25, 0.5, 0.75, 1.0]
    assert solver(79).FACTS == seedbed.WHY
    assert solver(80).FACTS == seedbed.CROSS
    assert shown(81) == "versions"  # ค
    assert shown(82) == "two"  # ค
    assert shown(83) == "all_wavy"  # ค
    assert shown(84) == "sex_linked"  # ก
    assert shown(85) == "crossed"  # ง
    assert shown(86) == "four"  # ก
    assert shown(87) == "all_brown"  # ข
    assert shown(88) == "eight"  # ข
    assert shown(89) == "no_young"  # ง
    assert shown(90) == "skin"  # ข
    assert solver(82).paper() == ["ค"]
    assert solver(83).paper() == ["ค"]
    assert solver(84).paper() == ["ก"]
    assert solver(85).paper() == ["ง"]
    assert solver(86).paper() == ["ก"]
    assert solver(87).paper() == ["ข"]
    assert solver(88).paper() == ["ข"]


def test_the_kinship_and_progeny_plates_draw_what_the_solvers_say():
    assert solver(81).FACTS == progeny.IDEAS
    assert solver(82).FACTS == progeny.PAIRS
    assert solver(83).FACTS == progeny.FAMILIES
    assert solver(86).FACTS == progeny.FLOWERS
    for number, families in ((83, progeny.FAMILIES), (86, progeny.FLOWERS)):
        module = solver(number)
        ours = module.looks if number == 83 else module.shows
        for parents in families.values():                      # two separate ways to list the children
            assert ours(parents) == {progeny.looks(child) for child in progeny.offspring(*parents)}
    assert solver(87).FACTS == progeny.RABBITS
    for pair in progeny.RABBITS.values():
        assert sorted(solver(87).coats(pair)) == sorted(progeny.coat(child[0]) for child in progeny.offspring(*pair))
    assert solver(84).FACTS == kinship.GENES
    assert solver(85).FACTS == kinship.PARENTS
    assert all(solver(85).like_parent(pair) == kinship.like_a_parent(name) for name, pair in kinship.PARENTS.items())
    assert solver(88).FACTS == kinship.BLOOD
    assert all(solver(88).kinds(pair) == kinship.blood_kinds(name) for name, pair in kinship.BLOOD.items())
    assert solver(89).FACTS == kinship.ISLANDS
    assert solver(90).FACTS == kinship.POOLS
    assert shown(91) == "nearest"  # ข
    assert shown(92) == "tenth"  # ข
    assert shown(93) == "two_makers"  # ข
    assert shown(94) == "hormone"  # ก
    assert shown(95) == "thyroid_weak"  # ก
    assert shown(96) == "glucagon"  # ค
    assert shown(97) == "kidney"  # ก
    assert shown(98) == "store"  # ข
    assert shown(99) == "lobster"  # ง
    assert shown(100) == "ball"  # ง
    assert solver(91).paper() == ["ข"]
    assert solver(92).paper() == ["ข"]
    assert solver(98).paper() == ["ข"]
    assert solver(99).paper() == ["ง"]


def test_the_mover_and_summons_plates_draw_what_the_solvers_say():
    assert solver(91).FACTS == {name: mover.differences(name) for name in mover.ROWS}
    assert all(len(letters) == len(mover.STANDARD) for letters in mover.ROWS.values())
    assert solver(92).FACTS == mover.RECESSIVES
    assert solver(93).FACTS == summons.TARGETS
    assert solver(94).FACTS == summons.TRIGGERS
    assert solver(95).FACTS == summons.TESTS
    assert summons.verdict("thyroid_weak") == ("thyroid", "too little") and summons.verdict("pituitary_wild") == ("pituitary", "too much")
    assert summons.verdict("thyroid_wild") == ("thyroid", "too much") and summons.verdict("pituitary_weak") == ("pituitary", "too little")
    assert solver(96).FACTS == summons.LIVER
    assert solver(97).FACTS == summons.ORGANS
    assert solver(98).FACTS == mover.MUSCLE
    assert solver(99).FACTS == mover.SOFT
    assert {name: axes for name, (axes, _) in solver(100).FACTS.items()} == mover.JOINTS
