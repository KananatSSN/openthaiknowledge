"""POSN 2568 biology: solvers against the paper, stems re-read, and the plates' specs."""

from collections import Counter
from importlib import import_module
from random import Random

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures.registry import diagram_path
from otk.sets._support import tally_diagrams as tally
from otk.sets._support import reef_diagrams as reef
from otk.sets._support import instinct_diagrams as instinct
from otk.sets._support import kindred_diagrams as kindred
from otk.sets._support import impulse_diagrams as impulse
from otk.sets._support import gland_diagrams as gland
from otk.sets._support import guard_diagrams as guard
from otk.sets._support import filter_diagrams as filter_plates
from otk.sets._support import fuel_diagrams as fuel
from otk.sets._support import airway_diagrams as airway
from otk.sets._support import sprout_diagrams as sprout
from otk.sets._support import sap_diagrams as sap
from otk.sets._support import evolve_diagrams as evolve
from otk.sets._support import bloom_diagrams as bloom
from otk.sets._support import heredity_diagrams as heredity
from otk.sets._support import toolkit_diagrams as toolkit
from otk.sets._support import organelle_diagrams as organelle
from otk.sets._support import vesicle_diagrams as vesicle
from otk.sets._support import compound_diagrams as compound
from otk.sets._support import inquiry_diagrams as inquiry
from otk.sets.biology.olympiad import posn2568 as sets

NUMBERS = tuple(range(1, 101))
FAMILIES = (compound.LIPID_PANELS, compound.SUGAR_PANELS, compound.SIDE_CHAIN_PANELS,
            compound.WATER_PLATES, compound.ENERGY_GRAPHS, inquiry.REPORT_PANELS,
            inquiry.WELL_PANELS, inquiry.DESIGN_PANELS, inquiry.ELEMENT_PANELS,
            inquiry.UPTAKE_GRAPHS,
            organelle.PLAN_PANELS, organelle.MIX_PANELS, organelle.LINEUP_PANELS,
            organelle.PLANT_CELL_PANELS, organelle.PLOIDY_PANELS, vesicle.VESICLE_PANELS,
            vesicle.MITO_PANELS, vesicle.ATP_PLATES, vesicle.OBJECTIVE_PANELS,
            vesicle.BASE_PANELS,
            heredity.CHILD_PANELS, heredity.TRISOMY_PANELS, heredity.RABBIT_PANELS,
            heredity.CARRIER_TREES, heredity.PEA_PANELS, toolkit.SQUASH_PANELS,
            toolkit.ANTICODON_PANELS, toolkit.CUT_PANELS, toolkit.PROFILE_PANELS,
            toolkit.GENE_CARRIER_PANELS,
            evolve.PRODUCT_PANELS, evolve.CHANGED_PANELS, evolve.BEETLE_PANELS,
            evolve.POLLEN_BARRIER_PANELS, evolve.HYBRID_PANELS, bloom.RT_PANELS,
            bloom.DIVISION_PLATES, bloom.FLOWER_PLATES, bloom.SUNFLOWER_PLATES,
            bloom.SEED_STORE_PANELS,
            sprout.STORE_PANELS, sprout.TIP_PLATES, sprout.WALL_PANELS,
            sprout.POTOMETER_PANELS, sprout.SEEDLING_PANELS, sap.ROUTE_PLATES,
            sap.FLOW_PLATES, sap.DISH_PANELS, sap.DAY_PANELS,
            sap.MOVEMENT_PANELS,
            fuel.SURFACE_PANELS, fuel.LEAF_PANELS, fuel.CHLOROPLAST_PLATES,
            fuel.GUT_PANELS, fuel.GLAND_PLATES, airway.BREATHER_PANELS,
            airway.SWALLOW_PLATES, airway.BIRD_PLATES, airway.AIR_SAC_PANELS,
            airway.FISH_PLATES,
            guard.DIVE_PANELS, guard.WHITE_CELL_PANELS, guard.GRAFT_PANELS,
            guard.ALLERGY_PLATES, guard.ROUTE_PANELS, filter_plates.NEPHRON_PLATES,
            filter_plates.EXCRETORY_PANELS, filter_plates.WATER_PANELS, filter_plates.EYE_PLATES,
            filter_plates.RECEPTOR_PANELS,
            impulse.SYNAPSE_PANELS, impulse.LAYOUT_PANELS, impulse.SINGLE_CELL_PANELS,
            impulse.MOVER_PANELS, impulse.LEG_PANELS, gland.PITUITARY_PLATES,
            gland.CLOSE_UP_PANELS, gland.INSULIN_PANELS, gland.TESTIS_PLATES,
            gland.MONTH_PLATES,
            instinct.CLEAVAGE_PANELS, instinct.WHY_PANELS, instinct.INNATE_PANELS,
            instinct.SIGNAL_PANELS, instinct.CHANGE_PANELS, kindred.BEARER_PANELS,
            kindred.OVULE_PANELS, kindred.SPOROPHYLL_PANELS, kindred.OPENING_PANELS,
            kindred.BLOOD_PANELS,
            tally.PROKARYOTE_PANELS, tally.FUNGUS_PANELS, tally.LIMIT_PANELS,
            tally.RECAPTURE_PANELS, tally.HABITAT_PANELS, reef.AGE_TABLE_PANELS,
            reef.NEIGHBOUR_PANELS, reef.CHAIN_PLATES, reef.WATER_STEP_PANELS,
            reef.WOLF_PLATES)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: The stems each question's cases use.
PANEL_STEMS = {1: sets.REPORT_STEMS, 2: sets.WELL_STEMS, 3: sets.DESIGN_STEMS,
               4: sets.LIPID_STEMS, 5: sets.SUGAR_STEMS, 6: sets.SIDE_CHAIN_STEMS,
               7: sets.ELEMENT_STEMS, 8: sets.WATER_STEMS, 9: sets.ENERGY_STEMS,
               10: sets.UPTAKE_STEMS,
               11: sets.VESICLE_STEMS, 12: sets.MITO_STEMS, 13: sets.ATP_STEMS,
               14: sets.OBJECTIVE_STEMS, 15: sets.PLAN_STEMS, 16: sets.MIX_STEMS,
               17: sets.LINEUP_STEMS, 18: sets.PLANT_CELL_STEMS, 19: sets.PLOIDY_STEMS,
               20: sets.BASE_STEMS,
               21: sets.SQUASH_STEMS, 22: sets.ANTICODON_STEMS, 23: sets.CHILD_STEMS,
               24: sets.TRISOMY_STEMS, 25: sets.RABBIT_STEMS, 26: sets.CARRIER_STEMS,
               27: sets.PEA_STEMS, 28: sets.CUT_STEMS, 29: sets.PROFILE_STEMS,
               30: sets.GENE_CARRIER_STEMS,
               31: sets.PRODUCT_STEMS, 32: sets.RT_STEMS, 33: sets.CHANGED_STEMS,
               34: sets.BEETLE_STEMS, 35: sets.POLLEN_BARRIER_STEMS, 36: sets.HYBRID_STEMS,
               37: sets.DIVISION_STEMS, 38: sets.FLOWER_GENERATION_STEMS, 39: sets.SUNFLOWER_STEMS,
               40: sets.SEED_STORE_STEMS,
               41: sets.STORE_STEMS, 42: sets.TIP_STEMS, 43: sets.WALL_KIND_STEMS,
               44: sets.POTOMETER_STEMS, 45: sets.ROUTE_STEMS, 46: sets.FLOW_STEMS,
               47: sets.SEEDLING_STEMS, 48: sets.DISH_STEMS, 49: sets.DAY_STEMS,
               50: sets.MOVEMENT_STEMS,
               51: sets.SURFACE_STEMS, 52: sets.LEAF_KIND_STEMS, 53: sets.CHLOROPLAST_STEMS,
               54: sets.GUT_STEMS, 55: sets.GLAND_STEMS, 56: sets.BREATHER_STEMS,
               57: sets.SWALLOW_STEMS, 58: sets.BIRD_STEMS, 59: sets.AIR_SAC_STEMS,
               60: sets.FISH_STEMS,
               61: sets.DIVE_STEMS, 62: sets.WHITE_CELL_STEMS, 63: sets.GRAFT_STEMS,
               64: sets.ALLERGY_STEMS, 65: sets.NEPHRON_PART_STEMS, 66: sets.EXCRETORY_STEMS,
               67: sets.WATER_ADH_STEMS, 68: sets.NERVE_ROUTE_STEMS, 69: sets.EYE_STEMS,
               70: sets.RECEPTOR_CELL_STEMS,
               71: sets.SYNAPSE_STEMS, 72: sets.LAYOUT_STEMS, 73: sets.PROTIST_MOTION_STEMS,
               74: sets.MOVER_STEMS, 75: sets.LEG_STEMS, 76: sets.PITUITARY_STEMS,
               77: sets.GLAND_CLOSE_UP_STEMS, 78: sets.INSULIN_STEMS, 79: sets.TESTIS_STEMS,
               80: sets.MONTH_STEMS,
               81: sets.CLEAVAGE_STEMS, 82: sets.WHY_STEMS, 83: sets.INNATE_STEMS,
               84: sets.SIGNAL_STEMS, 85: sets.CHANGE_STEMS, 86: sets.BEARER_STEMS,
               87: sets.OVULE_STEMS, 88: sets.SPOROPHYLL_STEMS, 89: sets.OPENING_STEMS,
               90: sets.BLOOD_PIGMENT_STEMS,
               91: sets.PROKARYOTE_STEMS, 92: sets.FUNGUS_STEMS, 93: sets.LIMIT_STEMS,
               94: sets.RECAPTURE_STEMS, 95: sets.HABITAT_STEMS, 96: sets.AGE_TABLE_STEMS,
               97: sets.NEIGHBOUR_STEMS, 98: sets.CHAIN_STEMS, 99: sets.WATER_STEP_STEMS,
               100: sets.WOLF_STEMS}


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
    assert shown(11) == "receptor"  # ค
    assert shown(12) == "synthase_block"  # ข
    assert shown(13) == "glycolysis"  # ข
    assert shown(14) == "forty"  # ก
    assert shown(15) == "bacterium"  # ก
    assert shown(16) == "enzyme_maker"  # ค
    assert shown(17) == "metaphase1"  # ข
    assert shown(18) == "companion"  # ง
    assert shown(19) == "megasporocyte"  # ค
    assert shown(20) == "single_dna"  # ข
    assert shown(21) == "metaphase"  # ง
    assert shown(22) == "met"  # ก
    assert shown(23) == "wavy_b"  # ข
    assert shown(24) == "same_twice"  # ง
    assert shown(25) == "chinchilla"  # ข
    assert shown(26) == "sure_carrier"  # ง
    assert shown(27) == "two_traits"  # ข
    assert shown(28) == "five_end"  # ข
    assert shown(29) == "mixed"  # ง
    assert shown(30) == "virus"  # ข
    assert shown(31) == "tangled"  # ข
    assert shown(32) == "extract"  # ค
    assert shown(33) == "silent"  # ข
    assert shown(34) == "selection"  # ค
    assert shown(35) == "no_tube"  # ค
    assert shown(36) == "weak_grandchildren"  # ข
    assert shown(37) == "four_spores"  # ข
    assert shown(38) == "pollen_tube"  # ค
    assert shown(39) == "bract"  # ง
    assert shown(40) == "bean"  # ค
    assert solver(32).paper() == ["ค"]
    assert solver(40).paper() == ["ค"]
    assert shown(41) == "sweet_potato"  # ง
    assert shown(42) == "protoderm"  # ค
    assert shown(43) == "sieve_tube"  # ข
    assert shown(44) == "fan"  # ค
    assert shown(45) == "pump"  # ก
    assert shown(46) == "high_end"  # ง
    assert shown(47) == "side_light"  # ข
    assert shown(48) == "aba"  # ง
    assert shown(49) == "short"  # ข
    assert shown(50) == "trap"  # ข
    assert shown(51) == "many_open"  # ง
    assert shown(52) == "sun"  # ข
    assert shown(53) == "rubisco"  # ค
    assert shown(54) == "chicken"  # ค
    assert shown(55) == "villi"  # ก
    assert shown(56) == "frog"  # ก
    assert shown(57) == "saliva_gland"  # ก
    assert shown(58) == "lung"  # ข
    assert shown(59) == "high_place"  # ค
    assert shown(60) == "from_gills"  # ข
    assert shown(61) == "deep"  # ก
    assert shown(62) == "neutrophil"  # ค
    assert shown(63) == "killer_t"  # ง
    assert shown(64) == "release"  # ค
    assert shown(65) == "ascending"  # ข
    assert shown(66) == "funnel"  # ค
    assert shown(67) == "desert"  # ง
    assert shown(68) == "parasympathetic"  # ข
    assert shown(69) == "iris"  # ค
    assert shown(70) == "hair_cell"  # ง
    assert shown(71) == "enzyme_blocked"  # ค
    assert shown(72) == "flatworm"  # ง
    assert shown(73) == "diatom"  # ง
    assert shown(74) == "earthworm"  # ข
    assert shown(75) == "straight"  # ก
    assert shown(76) == "front_lobe"  # ง
    assert shown(77) == "thyroid"  # ข
    assert shown(78) == "type_2"  # ง
    assert shown(79) == "leydig"  # ง
    assert shown(80) == "ovulation"  # ง
    assert shown(81) == "bird"  # ค
    assert shown(82) == "offspring"  # ข
    assert shown(83) == "egg_rolling"  # ค
    assert shown(84) == "firefly"  # ข
    assert shown(85) == "monkey"  # ง
    assert shown(86) == "psilotum"  # ค
    assert shown(87) == "spike_moss"  # ก
    assert shown(88) == "ovule_scale"  # ง
    assert shown(89) == "deuterostome"  # ค
    assert shown(90) == "bee"  # ก
    assert shown(91) == "mycoplasma"  # ง
    assert shown(92) == "truffle"  # ข
    assert shown(93) == "deer_food"  # ค
    assert shown(94) == "paper"  # ข
    assert shown(95) == "empty"  # ค
    assert shown(96) == "paper"  # ข
    assert shown(97) == "seaweed"  # ค
    assert shown(98) == "bird"  # ข
    assert shown(99) == "bloom"  # ข
    assert shown(100) == "crash"  # ง
    assert solver(94).paper() == ["ข"]
    assert solver(87).paper() == ["ก"]
    assert solver(76).paper() == ["ง"]
    assert solver(41).paper() == ["ง"]
    assert solver(23).paper() == ["ข"]
    assert solver(25).paper() == ["ข"]
    assert solver(19).paper() == ["ค"]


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


def test_the_vesicle_and_organelle_plates_draw_what_the_solvers_say():
    for kind, (oxygen, gradient, atp) in vesicle.MITO_STATES.items():
        runs, through, leaks = solver(12).FACTS[kind]
        assert (oxygen > 10) == runs and (gradient > 100) == (not through) and (oxygen > 100) == leaks
        assert (atp == 100) == (kind == "untreated")
    assert {k: v[0] for k, v in solver(13).FACTS.items()} == vesicle.ATP_STAGES
    assert solver(14).FACTS == {k: (p, na, oil) for k, (p, na, _, oil) in vesicle.OBJECTIVES.items()}
    assert solver(16).FACTS == organelle.ORGANELLE_MIXES
    assert solver(19).FACTS == organelle.PLOIDIES
    assert {k: v[:4] for k, v in solver(20).FACTS.items()} == vesicle.BASES
    assert all(sum(shares) == 100 for shares in vesicle.BASES.values())


def test_the_heredity_and_toolkit_plates_draw_what_the_solvers_say():
    assert solver(23).FACTS == heredity.CHILDREN
    couples = {"paper": (("Hh", "BB"), ("hh", "Ai")), "a_only": (("Hh", "AA"), ("hh", "ii")),
               "ab_only": (("Hh", "AA"), ("Hh", "BB")), "a_or_o": (("HH", "Ai"), ("Hh", "Ai"))}
    for case, couple in couples.items():
        looks = {solver(23).look(g) for g in solver(23).children(*couple)}
        assert [k for k, v in heredity.CHILDREN.items() if v in looks] == [solver(23).PICTURE[case]]
    for kind, own in heredity.SETS_OF_21.items():
        hers = [k for k in own if k.startswith("m")]
        assert solver(24).FACTS[kind] == (len(own), len(hers), len(set(hers)))
    assert tuple(solver(25).FACTS) == heredity.COATS
    for kind, (parents, first, later) in heredity.PEA_CROSSES.items():
        seen = tuple({"".join(map(str, seed)) for seed in seeds} for seeds in (parents, first, later))
        assert solver(27).FACTS[kind] == seen
    assert {k: v[:2] for k, v in solver(21).FACTS.items()} == toolkit.SQUASHES
    for kind, anticodon in toolkit.ANTICODONS.items():
        assert solver(22).FACTS[kind] == (anticodon, anticodon.translate(str.maketrans("ACGU", "UGCA")))
    assert solver(28).FACTS == toolkit.SITES
    for kind, (one, two) in toolkit.PROFILES.items():
        first, second = ({band for place in sample for band in place} for sample in (one, two))
        assert solver(29).FACTS[kind] == (len(first & second), len(second))


def test_the_evolve_and_bloom_plates_draw_what_the_solvers_say():
    before = evolve.protein(evolve.ORIGINAL)
    assert before == ("Met", "Glu", "Trp", "Leu")
    for kind, dna in evolve.CHANGED.items():
        after = evolve.protein(dna)
        added = int(dna == evolve.ORIGINAL[:3] + "G" + evolve.ORIGINAL[3:-1])
        assert solver(33).FACTS[kind] == (len(after), sum(a != b for a, b in zip(before, after)), added)
    for kind, (was, now) in evolve.BEETLES.items():
        assert (sum(now) > sum(was)) == (solver(34).FACTS[kind][0] == "arrival")
    assert solver(36).FACTS == evolve.HYBRIDS
    assert tuple(solver(32).FACTS) == bloom.RT_STEPS
    assert tuple(solver(37).FACTS) == bloom.DIVISIONS
    assert tuple(solver(38).FACTS) == bloom.FLOWER_PARTS
    assert tuple(solver(39).FACTS) == bloom.SUNFLOWER_PARTS
    assert tuple(solver(40).FACTS) == bloom.SEEDS


def test_the_sprout_and_sap_plates_draw_what_the_solvers_say():
    for number, parts in ((41, sprout.STORES), (42, sprout.TIP_PARTS), (43, sprout.WALLS), (44, sprout.POTOMETERS),
                          (47, sprout.SEEDLINGS), (45, sap.ROOT_ROUTE), (46, sap.PHLOEM_FLOW), (50, sap.MOVEMENTS)):
        assert tuple(solver(number).FACTS) == parts
    assert solver(48).FACTS == {kind: 100 * up // sap.SEEDS_PER_DISH for kind, up in sap.DISHES.items()}
    for kind, (night, lamp) in solver(49).FACTS.items():
        assert round(sap.longest_night(kind), 1) == night
        assert lamp == (len(sap.DAYS[kind]) > 1)


def test_the_fuel_and_airway_plates_draw_what_the_solvers_say():
    assert solver(51).FACTS == fuel.SURFACES
    assert solver(59).FACTS == airway.AIR_SACS
    for number, parts in ((52, fuel.LEAVES), (53, fuel.CHLOROPLAST), (54, fuel.GUTS), (55, fuel.GLANDS), (56, airway.BREATHERS),
                          (57, airway.SWALLOW), (58, airway.BIRD_AIR), (60, airway.FISH_BLOOD)):
        assert tuple(solver(number).FACTS) == parts


def test_the_guard_and_filter_plates_draw_what_the_solvers_say():
    assert {k: f[0] for k, f in solver(61).FACTS.items()} == guard.DIVE
    assert solver(67).FACTS == filter_plates.WATER_STATES
    assert solver(68).FACTS == guard.NERVE_ROUTES
    for number, parts in ((62, guard.WHITE_CELLS), (63, guard.GRAFT), (64, guard.ALLERGY), (65, filter_plates.NEPHRON),
                          (66, filter_plates.EXCRETORY), (69, filter_plates.EYE), (70, filter_plates.RECEPTORS)):
        assert tuple(solver(number).FACTS) == parts


def test_the_impulse_and_gland_plates_draw_what_the_solvers_say():
    assert solver(71).FACTS == impulse.SYNAPSES
    assert solver(75).FACTS == impulse.LEGS
    assert solver(78).FACTS == gland.INSULIN
    for number, parts in ((72, impulse.LAYOUTS), (73, impulse.SINGLE_CELLS), (74, impulse.MOVERS), (76, gland.PITUITARY),
                          (77, gland.CLOSE_UPS), (79, gland.TESTIS), (80, gland.MONTH)):
        assert tuple(solver(number).FACTS) == parts


def test_the_instinct_and_kindred_plates_draw_what_the_solvers_say():
    assert solver(89).FACTS == kindred.OPENINGS
    for number, parts in ((81, instinct.CLEAVAGES), (82, instinct.WHYS), (83, instinct.INNATE), (84, instinct.SIGNALS), (85, instinct.CHANGES),
                          (86, kindred.BEARERS), (87, kindred.OVULES), (88, kindred.SPOROPHYLLS), (90, kindred.BLOODS)):
        assert tuple(solver(number).FACTS) == parts


def test_the_tally_and_reef_plates_draw_what_the_solvers_say():
    assert solver(94).FACTS == tally.RECAPTURES
    assert solver(95).FACTS == tally.HABITATS
    assert solver(96).FACTS == reef.AGE_TABLES
    assert solver(100).FACTS == reef.WOLF_YEARS
    for number, parts in ((91, tally.PROKARYOTES), (92, tally.FUNGI), (93, tally.LIMITS), (97, reef.NEIGHBOURS), (98, reef.CHAIN), (99, reef.WATER_STEPS)):
        assert tuple(solver(number).FACTS) == parts
