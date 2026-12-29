"""POSN 2565 biology: solvers against the paper, stems re-read, and the plates' specs."""

from collections import Counter
from importlib import import_module
from random import Random

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures.registry import diagram_path
from otk.sets._support import envoy_diagrams as envoy
from otk.sets._support import wingbeat_diagrams as wingbeat
from otk.sets._support import burrow_diagrams as burrow
from otk.sets._support import offspring_diagrams as offspring
from otk.sets._support import glade_diagrams as glade
from otk.sets._support import ledger_diagrams as ledger
from otk.sets._support import hatch_diagrams as hatch
from otk.sets._support import parch_diagrams as parch
from otk.sets._support import amplify_diagrams as amplify
from otk.sets._support import strata_diagrams as strata
from otk.sets._support import menagerie_diagrams as menagerie
from otk.sets._support import recipe_diagrams as recipe
from otk.sets._support import fringe_diagrams as fringe
from otk.sets._support import wiring_diagrams as wiring
from otk.sets._support import corolla_diagrams as corolla
from otk.sets._support import ripen_diagrams as ripen
from otk.sets._support import pairing_diagrams as pairing
from otk.sets._support import upkeep_diagrams as upkeep
from otk.sets._support import border_diagrams as border
from otk.sets._support import ferment_diagrams as ferment
from otk.sets.biology.olympiad import posn2565 as sets

NUMBERS = tuple(range(1, 101))
FAMILIES = (border.DUTY_PANELS, border.MOLECULE_PLATES, border.DOOR_PANELS,
            border.SUGAR_PANELS, border.WAY_PANELS, ferment.LOOP_PLATES,
            ferment.FOUND_PANELS, ferment.FUEL_PANELS, ferment.COLCHICINE_PANELS,
            ferment.KIND_PANELS,
            pairing.TALLY_PANELS, pairing.TESTCROSS_PANELS, pairing.COUPLE_PANELS,
            pairing.FEATHER_PANELS, upkeep.FOOD_PANELS, upkeep.SPLIT_PANELS,
            upkeep.REACTION_PANELS, upkeep.SENSOR_PLATES, upkeep.CLOT_PANELS,
            upkeep.DRIVE_PANELS,
            corolla.FLOWER_PLAN_PANELS, corolla.TRUNK_PLATES, corolla.SAC_PLATES,
            corolla.FATE_PLATES, corolla.CORD_PANELS, ripen.GUARD_PANELS,
            ripen.NIGHT_PANELS, ripen.TURN_PANELS, ripen.LEAF_PANELS,
            ripen.PEAK_PANELS,
            fringe.PROKARYOTE_PANELS, fringe.MOULD_PANELS, fringe.FUNGUS_PANELS,
            wiring.SPIKE_PANELS, wiring.BRAIN_PLATES, wiring.ANSWER_PANELS,
            wiring.EFFECT_PANELS, wiring.TASTE_PLATES, wiring.EAR_PLATES,
            wiring.RETINA_PANELS,
            menagerie.PLANT_PANELS, menagerie.GROUP_PANELS, menagerie.LAYER_PANELS,
            menagerie.WASTE_PANELS, recipe.SKIN_PANELS, recipe.DUCT_PANELS,
            recipe.SODIUM_PLATES, recipe.COPYING_PLATES, recipe.STRAND_PLATES,
            recipe.TOOL_PANELS,
            amplify.STAGE_PLATES, amplify.CELL_PANELS, amplify.ELECTRON_PLATES,
            amplify.BALANCE_PANELS, amplify.COLOUR_PLATES, amplify.CATCH_PANELS,
            strata.ROOT_PLATES, strata.STEM_PLATES, strata.SLICE_PLATES,
            strata.PIPE_PANELS,
            hatch.EGG_PANELS, hatch.SPERM_PLATES, hatch.FROG_PANELS,
            hatch.HELP_PANELS, hatch.EMBRYO_PANELS, hatch.GERM_PLATES,
            hatch.COUNT_PANELS, parch.PORE_PANELS, parch.WALL_PLATES,
            parch.APHID_PLATES,
            glade.MEETING_PANELS, glade.FEEDER_PANELS, glade.CHAIN_PANELS,
            glade.ROLE_PANELS, glade.LOOK_PANELS, glade.ROCK_PANELS,
            glade.LESSON_PANELS, ledger.OVARY_PLATES, ledger.HERD_PANELS,
            ledger.PEA_PANELS,
            burrow.FAMILY_PANELS, burrow.LITTER_PANELS, burrow.RULE_PANELS,
            burrow.DARWIN_PANELS, burrow.POOL_PANELS, offspring.SHARE_PANELS,
            offspring.TILE_PANELS, offspring.RATIO_PANELS, offspring.GRID_PANELS,
            offspring.PRIME_PANELS,
            envoy.SIGNAL_PANELS, envoy.FORMULA_PANELS, envoy.GROWTH_PANELS,
            envoy.FAULT_PANELS, envoy.TRIGGER_PANELS, wingbeat.ISOLATION_PANELS,
            wingbeat.EVENT_PANELS, wingbeat.LENGTH_PANELS, wingbeat.MOVER_PANELS,
            wingbeat.STROKE_PANELS)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: The stems each question's cases use.
PANEL_STEMS = {1: sets.DUTY_STEMS, 2: sets.MOLECULE_STEMS, 3: sets.LOOP_STEMS,
               4: sets.FOUND_STEMS, 5: sets.DOOR_STEMS, 6: sets.FUEL_STEMS,
               7: sets.COLCHICINE_STEMS, 8: sets.KIND_STEMS, 9: sets.SUGAR_STEMS,
               10: sets.WAY_STEMS,
               11: sets.TALLY_STEMS, 12: sets.TESTCROSS_STEMS, 13: sets.COUPLE_STEMS,
               14: sets.FEATHER_STEMS, 15: sets.FOOD_STEMS, 16: sets.SPLIT_STEMS,
               17: sets.REACTION_STEMS, 18: sets.SENSOR_STEMS, 19: sets.CLOT_STEMS,
               20: sets.DRIVE_STEMS,
               21: sets.GUARD_STEMS, 22: sets.NIGHT_STEMS, 23: sets.TURN_STEMS,
               24: sets.FLOWER_PLAN_STEMS, 25: sets.LEAF_STEMS, 26: sets.TRUNK_STEMS,
               27: sets.PEAK_STEMS, 28: sets.SAC_STEMS, 29: sets.FATE_STEMS,
               30: sets.CORD_STEMS,
               31: sets.SPIKE_STEMS, 32: sets.BRAIN_STEMS, 33: sets.ANSWER_STEMS,
               34: sets.EFFECT_STEMS, 35: sets.TASTE_STEMS, 36: sets.EAR_STEMS,
               37: sets.RETINA_STEMS, 38: sets.PROKARYOTE_STEMS, 39: sets.MOULD_STEMS,
               40: sets.FUNGUS_STEMS,
               41: sets.PLANT_STEMS, 42: sets.GROUP_STEMS, 43: sets.LAYER_STEMS,
               44: sets.WASTE_STEMS, 45: sets.SKIN_STEMS, 46: sets.DUCT_STEMS,
               47: sets.SODIUM_STEMS, 48: sets.COPYING_STEMS, 49: sets.STRAND_STEMS,
               50: sets.TOOL_STEMS,
               51: sets.STAGE_STEMS, 52: sets.CELL_STEMS, 53: sets.ROOT_STEMS,
               54: sets.STEM_STEMS, 55: sets.SLICE_STEMS, 56: sets.ELECTRON_STEMS,
               57: sets.BALANCE_STEMS, 58: sets.COLOUR_STEMS, 59: sets.CATCH_STEMS,
               60: sets.PIPE_STEMS,
               61: sets.PORE_STEMS, 62: sets.WALL_STEMS, 63: sets.APHID_STEMS,
               64: sets.EGG_STEMS, 65: sets.SPERM_STEMS, 66: sets.FROG_STEMS,
               67: sets.HELP_STEMS, 68: sets.EMBRYO_STEMS, 69: sets.GERM_STEMS,
               70: sets.COUNT_STEMS,
               71: sets.OVARY_STEMS, 72: sets.MEETING_STEMS, 73: sets.HERD_STEMS,
               74: sets.FEEDER_STEMS, 75: sets.CHAIN_STEMS, 76: sets.ROLE_STEMS,
               77: sets.LOOK_STEMS, 78: sets.ROCK_STEMS, 79: sets.LESSON_STEMS,
               80: sets.PEA_STEMS,
               81: sets.SHARE_STEMS, 82: sets.TILE_STEMS, 83: sets.RATIO_STEMS,
               84: sets.GRID_STEMS, 85: sets.PRIME_STEMS, 86: sets.KIN_STEMS,
               87: sets.LITTER_STEMS, 88: sets.RULE_STEMS, 89: sets.DARWIN_STEMS,
               90: sets.POOL_STEMS,
               91: sets.APART_STEMS, 92: sets.CHANCE_STEMS, 93: sets.ENVOY_STEMS,
               94: sets.FORMULA_STEMS, 95: sets.GROWTH_STEMS, 96: sets.SARCOMERE_STEMS,
               97: sets.FAULT_STEMS, 98: sets.TRIGGER_STEMS, 99: sets.MOVER_STEMS,
               100: sets.STROKE_STEMS}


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
    assert shown(11) == "sex_changes_it"  # ค
    assert shown(12) == "near"  # ง
    assert shown(13) == "mixed_short"  # ง
    assert shown(14) == "limited"  # ก
    assert shown(15) == "starch"  # ค
    assert shown(16) == "villus"  # ข
    assert shown(17) == "hydrolysis"  # ข
    assert shown(18) == "medulla"  # ข
    assert shown(19) == "plug"  # ค
    assert shown(20) == "bleeding"  # ค
    assert solver(11).paper() == ["ค"]
    assert solver(12).paper() == ["ง"]
    assert solver(13).paper() == ["ง"]
    assert solver(14).paper() == ["ก"]
    assert solver(19).paper() == ["ค"]
    assert solver(20).paper() == ["ค"]


def test_the_pairing_and_upkeep_plates_draw_what_the_solvers_say():
    assert solver(11).FACTS == pairing.TALLIES
    assert solver(12).FACTS == pairing.TESTCROSS
    assert {name: pairing.recombinants(name) for name in pairing.TESTCROSS} == {"free": 50, "near": 20, "locked": 0, "swapped": 20}
    assert solver(13).FACTS == pairing.COUPLES
    assert all(solver(13).legs(couple) == pairing.short_legs(name) for name, couple in pairing.COUPLES.items())
    assert solver(14).FACTS == pairing.FEATHERS
    assert solver(15).FACTS == upkeep.FOODS
    assert solver(16).FACTS == upkeep.SPLITS
    assert solver(17).FACTS == upkeep.REACTIONS
    assert solver(18).FACTS == upkeep.SENSORS
    assert solver(19).FACTS == upkeep.STEPS
    assert solver(20).FACTS == upkeep.DRIVES
    assert shown(21) == "many_kinds"  # ก
    assert shown(22) == "long_night"  # ง
    assert shown(23) == "to_water"  # ค
    assert shown(24) == "lily"  # ก
    assert shown(25) == "gene_hot"  # ก
    assert shown(26) == "heartwood"  # ง
    assert shown(27) == "natural"  # ง
    assert shown(28) == "egg"  # ข
    assert shown(29) == "wall"  # ก
    assert shown(30) == "crab"  # ง
    assert solver(22).paper() == ["ง"]
    assert solver(24).paper() == ["ก"]
    assert solver(25).paper() == ["ก"]
    assert solver(28).paper() == ["ข"]


def test_the_corolla_and_ripen_plates_draw_what_the_solvers_say():
    assert solver(21).FACTS == ripen.GUARDS
    assert solver(22).FACTS == ripen.NIGHTS
    assert all(sum(hours for hours, _ in day) == 24 for day in ripen.NIGHTS.values())
    assert [name for name in ripen.NIGHTS if ripen.longest_dark(name) >= ripen.CRITICAL_NIGHT] == ["long_night"]
    assert solver(23).FACTS == ripen.TURNS
    assert solver(24).FACTS == corolla.FLOWERS
    assert solver(25).FACTS == ripen.LEAVES
    assert solver(26).FACTS == corolla.TRUNK
    assert solver(27).FACTS == ripen.PEAKS
    assert solver(28).FACTS == corolla.SAC
    assert solver(29).FACTS == corolla.FATES
    assert solver(30).FACTS == corolla.CORDS
    assert shown(31) == "no_sodium"  # ก
    assert shown(32) == "cerebellum"  # ข
    assert shown(33) == "knee"  # ข
    assert shown(34) == "adrenal"  # ง
    assert shown(35) == "front"  # ง
    assert shown(36) == "bones"  # ข
    assert shown(37) == "fovea"  # ก
    assert shown(38) == "clostridium"  # ค
    assert shown(39) == "amoeba"  # ง
    assert shown(40) == "mycorrhiza"  # ก
    assert solver(36).paper() == ["ข"]
    assert solver(37).paper() == ["ก"]


def test_the_fringe_and_wiring_plates_draw_what_the_solvers_say():
    assert solver(31).FACTS == wiring.SPIKES
    assert solver(32).FACTS == wiring.BRAIN
    assert solver(33).FACTS == wiring.ANSWERS
    assert solver(34).FACTS == wiring.EFFECTS
    assert solver(35).FACTS == wiring.TASTE
    assert solver(36).FACTS == wiring.EAR
    assert solver(37).FACTS == wiring.RETINA
    assert solver(38).FACTS == fringe.PROKARYOTES
    assert solver(39).FACTS == fringe.MOULDS
    assert solver(40).FACTS == fringe.FUNGI
    assert shown(41) == "fern"  # ก
    assert shown(42) == "mollusc"  # ค
    assert shown(43) == "platypus"  # ค
    assert shown(44) == "fish"  # ง
    assert shown(45) == "hot"  # ข
    assert shown(46) == "both"  # ง
    assert shown(47) == "proximal"  # ง
    assert shown(48) == "polymerase"  # ข
    assert shown(49) == "two"  # ง
    assert shown(50) == "cutter"  # ก
    assert solver(47).paper() == ["ง"]
    assert solver(49).paper() == ["ง"]


def test_the_menagerie_and_recipe_plates_draw_what_the_solvers_say():
    assert solver(41).FACTS == menagerie.PLANTS
    assert solver(42).FACTS == menagerie.GROUPS
    assert solver(43).FACTS == menagerie.LAYERS
    assert solver(44).FACTS == menagerie.WASTES
    assert solver(45).FACTS == recipe.SKINS
    assert solver(46).FACTS == recipe.DUCTS
    assert solver(47).FACTS == recipe.SODIUM
    assert solver(48).FACTS == recipe.COPYING
    assert solver(49).FACTS == recipe.STRANDS
    assert all(solver(49).read(s) == recipe.amino_acids(n) for n, s in recipe.STRANDS.items())
    assert solver(50).FACTS == recipe.TOOLS
    assert shown(51) == "part"  # ก
    assert shown(52) == "meiosis"  # ง
    assert shown(53) == "endodermis"  # ค
    assert shown(54) == "phloem"  # ก
    assert shown(55) == "guard"  # ก
    assert shown(56) == "nadp"  # ง
    assert shown(57) == "even"  # ก
    assert shown(58) == "red"  # ก
    assert shown(59) == "maize"  # ค
    assert shown(60) == "bubble"  # ค
    assert solver(54).paper() == ["ก"]


def test_the_amplify_and_strata_plates_draw_what_the_solvers_say():
    assert solver(51).FACTS == amplify.STAGES
    assert solver(52).FACTS == amplify.CELLS
    assert solver(53).FACTS == strata.ROOT
    assert solver(54).FACTS == strata.STEM
    assert solver(55).FACTS == strata.LEAF
    assert solver(56).FACTS == amplify.ELECTRONS
    assert solver(57).FACTS == amplify.BALANCES
    assert solver(58).FACTS == amplify.COLOURS
    assert solver(59).FACTS == amplify.LEAVES
    assert solver(60).FACTS == strata.PIPES
    assert shown(61) == "closing"  # ง
    assert shown(62) == "strip"  # ค
    assert shown(63) == "sieve"  # ข
    assert shown(64) == "zygote"  # ง
    assert shown(65) == "cap"  # ข
    assert shown(66) == "legs"  # ก
    assert shown(67) == "insemination"  # ก
    assert shown(68) == "two_layers"  # ง
    assert shown(69) == "skin"  # ค
    assert shown(70) == "no_halving"  # ง
    assert solver(70).paper() == ["ง"]


def test_the_hatch_and_parch_plates_draw_what_the_solvers_say():
    assert solver(61).FACTS == parch.PORES
    assert solver(62).FACTS == parch.WALLS
    assert solver(63).FACTS == parch.APHID
    assert solver(64).FACTS == hatch.EGGS
    assert solver(65).FACTS == hatch.SPERM
    assert solver(66).FACTS == hatch.FROGS
    assert solver(67).FACTS == hatch.HELP
    assert solver(68).FACTS == hatch.EMBRYOS
    assert solver(69).FACTS == hatch.LAYERS
    assert solver(70).FACTS == hatch.COUNTS
    assert shown(71) == "yellow"  # ง
    assert shown(72) == "leftovers"  # ข
    assert shown(73) == "slow"  # ค
    assert shown(74) == "leaf"  # ก
    assert shown(75) == "litter"  # ง
    assert shown(76) == "mosquito"  # ก
    assert shown(77) == "many_bad"  # ข
    assert shown(78) == "lichen"  # ง
    assert shown(79) == "sticks"  # ง
    assert shown(80) == "like_neither"  # ง
    assert solver(73).paper() == ["ค"]
    assert solver(80).paper() == ["ง"]


def test_the_glade_and_ledger_plates_draw_what_the_solvers_say():
    assert solver(71).FACTS == ledger.OVARY
    assert solver(72).FACTS == glade.MEETINGS
    assert solver(73).FACTS == ledger.HERDS
    assert all(solver(73).rate(h) == ledger.growth(n) for n, h in ledger.HERDS.items())
    assert solver(74).FACTS == glade.FEEDERS
    assert solver(75).FACTS == glade.CHAINS
    assert solver(76).FACTS == glade.ROLES
    assert solver(77).FACTS == glade.LOOKS
    assert solver(78).FACTS == glade.ROCK
    assert solver(79).FACTS == glade.LESSONS
    assert solver(80).FACTS == ledger.PEAS
    assert shown(81) == "four"  # ค
    assert shown(82) == "triple"  # ง
    assert shown(83) == "tri"  # ข
    assert shown(84) == "both"  # ค, ง
    assert shown(85) == "six"  # ง
    assert shown(86) == "hidden"  # ง
    assert shown(87) == "chinchilla"  # -
    assert shown(88) == "blend"  # ง
    assert shown(89) == "trained"  # ง
    assert shown(90) == "most"  # ก
    assert solver(81).paper() == ["ค"]
    assert solver(82).paper() == ["ง"]
    assert solver(83).paper() == ["ข"]
    assert solver(84).paper() == ["ค", "ง"]
    assert solver(85).paper() == ["ง"]
    assert solver(86).paper() == ["ง"]
    assert solver(87).paper() == []
    assert solver(88).paper() == ["ง"]


def test_the_offspring_and_burrow_plates_draw_what_the_solvers_say():
    assert solver(81).FACTS == offspring.SHARES
    assert solver(82).FACTS == offspring.TILES
    assert solver(83).FACTS == offspring.RATIOS
    assert solver(84).FACTS == offspring.GRIDS
    assert all(solver(84).looks(g) == len(set(offspring.grid_looks(n))) for n, g in offspring.GRIDS.items())
    assert solver(85).FACTS == offspring.PRIMES
    assert all(solver(85).count(p) == offspring.prime_kinds(n) for n, p in offspring.PRIMES.items())
    assert solver(86).FACTS == burrow.FAMILIES
    assert solver(87).FACTS == burrow.LITTERS
    assert solver(88).FACTS == burrow.RULES
    assert solver(89).FACTS == burrow.DARWIN
    assert solver(90).FACTS == burrow.POOLS
    assert shown(91) == "breakdown"  # ข
    assert shown(92) == "founder"  # ข
    assert shown(93) == "hormone"  # ก
    assert shown(94) == "steroid"  # ข
    assert shown(95) == "acromegaly"  # ข
    assert shown(96) == "short"  # ก
    assert shown(97) == "antibody"  # ค
    assert shown(98) == "sugar"  # ก
    assert shown(99) == "amoeba"  # ค
    assert shown(100) == "bee_down"  # ค
    assert solver(91).paper() == ["ข"]
    assert solver(92).paper() == ["ข"]
    assert solver(93).paper() == ["ก"]
    assert solver(94).paper() == ["ข"]
    assert solver(95).paper() == ["ข"]
    assert solver(96).paper() == ["ก"]
    assert solver(97).paper() == ["ค"]
    assert solver(98).paper() == ["ก"]
    assert solver(99).paper() == ["ค"]
    assert solver(100).paper() == ["ค"]


def test_the_envoy_and_wingbeat_plates_draw_what_the_solvers_say():
    assert solver(91).FACTS == wingbeat.ISOLATION
    assert solver(92).FACTS == wingbeat.EVENTS
    assert solver(93).FACTS == envoy.SIGNALS
    for name, drawn in envoy.FORMULAS.items():
        assert solver(94).FACTS[name] == {**{e: drawn.count(e) for e in "CNOI"}, "rings": drawn.rings()}
    assert solver(95).FACTS == envoy.GROWTH
    assert solver(96).FACTS == wingbeat.LENGTHS
    assert (wingbeat.MYOSIN, wingbeat.ACTIN) == (1.6, 1.0)
    assert solver(97).FACTS == envoy.FAULTS
    assert solver(98).FACTS == envoy.TRIGGERS
    assert solver(99).FACTS == wingbeat.MOVERS
    assert solver(100).FACTS == wingbeat.STROKES
