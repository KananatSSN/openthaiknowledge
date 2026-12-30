"""POSN 2561 biology: solvers against the paper, stems re-read, and the plates' specs."""

from collections import Counter
from importlib import import_module
from random import Random

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures.registry import diagram_path
from otk.sets._support import giraffe_diagrams as giraffe
from otk.sets._support import plasma_diagrams as plasma
from otk.sets._support import helix_diagrams as helix
from otk.sets._support import snapdragon_diagrams as snapdragon
from otk.sets._support import sulphur_diagrams as sulphur
from otk.sets._support import peapod_diagrams as peapod
from otk.sets._support import lignin_diagrams as lignin
from otk.sets._support import follicle_diagrams as follicle
from otk.sets._support import carpel_diagrams as carpel
from otk.sets._support import waterweed_diagrams as waterweed
from otk.sets._support import zoospore_diagrams as zoospore
from otk.sets._support import conifer_diagrams as conifer
from otk.sets._support import oxalate_diagrams as oxalate
from otk.sets._support import gateway_diagrams as gateway
from otk.sets._support import letdown_diagrams as letdown
from otk.sets._support import disguise_diagrams as disguise
from otk.sets._support import cellophane_diagrams as cellophane
from otk.sets._support import thirst_diagrams as thirst
from otk.sets._support import cilium_diagrams as cilium
from otk.sets._support import refuel_diagrams as refuel
from otk.sets.biology.olympiad import posn2561 as sets

NUMBERS = tuple(range(1, 101))
FAMILIES = (cilium.AIRWAY_PLATES, cilium.EVENT_PANELS, cilium.PILE_PANELS,
            cilium.POLLEN_PANELS, cilium.LINE_PLATES, refuel.FUEL_PLATES,
            refuel.STEP_PANELS, refuel.ROAD_PLATES, refuel.BLOCK_PANELS,
            refuel.DRINK_PANELS,
            cellophane.BAG_PANELS, cellophane.HAIR_PANELS, cellophane.SEX_PANELS,
            cellophane.CHART_PANELS, cellophane.HEAD_PANELS, cellophane.COUPLE_PANELS,
            thirst.WATER_PANELS, thirst.AXIS_PANELS, thirst.WORK_PANELS,
            thirst.LOBE_PLATES,
            letdown.MILK_PLATES, letdown.ARM_PANELS, letdown.TISSUE_PANELS,
            letdown.SUGAR_PLATES, letdown.NEPHRON_PLATES, disguise.FRAME_PANELS,
            disguise.GUISE_PANELS, disguise.WALL_PANELS, disguise.ORIGIN_PANELS,
            disguise.PORE_PANELS,
            oxalate.STONE_PLATES, oxalate.KEEPER_PANELS, oxalate.SIGN_PANELS,
            oxalate.EYE_PLATES, oxalate.TONGUE_PANELS, gateway.NEURON_PANELS,
            gateway.MOMENT_PANELS, gateway.DRUG_PANELS, gateway.CHAIN_PLATES,
            gateway.KEY_PANELS,
            zoospore.CELL_PANELS, zoospore.HOME_PANELS, zoospore.SPORE_PANELS,
            zoospore.SLICE_PANELS, zoospore.ANIMAL_PANELS, conifer.PLANT_PANELS,
            conifer.KEY_PLATES, conifer.TREE_PLATES, conifer.TWIG_PLATES,
            conifer.ORGAN_PANELS,
            carpel.CYCLE_PLATES, carpel.OVULE_PLATES, carpel.FRUIT_PANELS,
            carpel.HORMONE_PANELS, carpel.MOVE_PANELS, waterweed.LAMP_PANELS,
            waterweed.TRADE_PLATES, waterweed.FIELD_PANELS, waterweed.JAR_PANELS,
            waterweed.PIPE_PLATES,
            lignin.LIGNIN_PANELS, lignin.LEAF_PANELS, lignin.STAGE_PANELS,
            lignin.GROWTH_PANELS, lignin.CHAIN_PANELS, follicle.MONTH_PLATES,
            follicle.HELP_PANELS, follicle.OVARY_PANELS, follicle.PLACENTA_PLATES,
            follicle.EGG_PLATES,
            sulphur.COUNT_PANELS, sulphur.MAP_PANELS, sulphur.TRAVEL_PANELS,
            sulphur.STORE_PLATES, sulphur.SOURCE_PANELS, peapod.SIGNAL_PANELS,
            peapod.MENDEL_PANELS, peapod.LOCUS_PANELS, peapod.PEA_PANELS,
            peapod.CROSS_PANELS,
            helix.RABBIT_PANELS, helix.STRAND_PLATES, helix.CODON_PANELS,
            helix.ENZYME_PANELS, helix.TUBE_PANELS, snapdragon.GAMETE_PANELS,
            snapdragon.SQUARE_PANELS, snapdragon.PETAL_PANELS, snapdragon.LIMB_PANELS,
            snapdragon.DRIFT_PANELS,
            giraffe.IDEA_PANELS, giraffe.POOL_PANELS, giraffe.GAS_PANELS,
            giraffe.LOOP_PANELS, giraffe.GUT_PANELS, plasma.SAC_PLATES,
            plasma.MAKER_PLATES, plasma.FLUID_PANELS, plasma.RH_PANELS,
            plasma.MUCUS_PANELS)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: The stems each question's cases use.
PANEL_STEMS = {1: sets.AIRWAY_STEMS, 2: sets.EVENT_STEMS, 3: sets.FUEL_STEMS,
               4: sets.STEP_STEMS, 5: sets.ROAD_STEMS, 6: sets.PILE_STEMS,
               7: sets.POLLEN_STEMS, 8: sets.LINE_STEMS, 9: sets.BLOCK_STEMS,
               10: sets.DRINK_STEMS,
               11: sets.BAG_STEMS, 12: sets.HAIR_STEMS, 13: sets.SEX_STEMS,
               14: sets.CHART_STEMS, 15: sets.HEAD_STEMS, 16: sets.COUPLE_STEMS,
               17: sets.WATER_STEMS, 18: sets.AXIS_STEMS, 19: sets.WORK_STEMS,
               20: sets.LOBE_STEMS,
               21: sets.MILK_STEMS, 22: sets.FRAME_STEMS, 23: sets.ARM_STEMS,
               24: sets.TISSUE_STEMS, 25: sets.GUISE_STEMS, 26: sets.WALL_STEMS,
               27: sets.ORIGIN_STEMS, 28: sets.PORE_STEMS, 29: sets.SUGAR_STEMS,
               30: sets.NEPHRON_STEMS,
               31: sets.STONE_STEMS, 32: sets.KEEPER_STEMS, 33: sets.NEURON_STEMS,
               34: sets.MOMENT_STEMS, 35: sets.DRUG_STEMS, 36: sets.SIGN_STEMS,
               37: sets.CHAIN_STEMS, 38: sets.EYE_STEMS, 39: sets.KEY_STEMS,
               40: sets.TONGUE_STEMS,
               41: sets.CELL_STEMS, 42: sets.HOME_STEMS, 43: sets.SPORE_STEMS,
               44: sets.PLANT_STEMS, 45: sets.PATH_STEMS, 46: sets.SLICE_STEMS,
               47: sets.ANIMAL_STEMS, 48: sets.TREE_STEMS, 49: sets.TWIG_STEMS,
               50: sets.ORGAN_STEMS,
               51: sets.CYCLE_STEMS, 52: sets.OVULE_STEMS, 53: sets.FRUIT_STEMS,
               54: sets.HORMONE_STEMS, 55: sets.MOVE_STEMS, 56: sets.LAMP_STEMS,
               57: sets.TRADE_STEMS, 58: sets.FIELD_STEMS, 59: sets.JAR_STEMS,
               60: sets.PIPE_STEMS,
               61: sets.LIGNIN_STEMS, 62: sets.LEAF_STEMS, 63: sets.MONTH_STEMS,
               64: sets.HELP_STEMS, 65: sets.OVARY_STEMS, 66: sets.STAGE_STEMS,
               67: sets.GROWTH_STEMS, 68: sets.PLACENTA_STEMS, 69: sets.EGG_STEMS,
               70: sets.LINK_STEMS,
               71: sets.COUNT_STEMS, 72: sets.MAP_STEMS, 73: sets.TRAVEL_STEMS,
               74: sets.STORE_STEMS, 75: sets.SOURCE_STEMS, 76: sets.SIGNAL_STEMS,
               77: sets.MENDEL_STEMS, 78: sets.LOCUS_STEMS, 79: sets.PEA_STEMS,
               80: sets.CROSS_STEMS,
               81: sets.GAMETE_STEMS, 82: sets.SQUARE_STEMS, 83: sets.PETAL_STEMS,
               84: sets.RABBIT_STEMS, 85: sets.STRAND_STEMS, 86: sets.CODON_STEMS,
               87: sets.ENZYME_STEMS, 88: sets.TUBE_STEMS, 89: sets.LIMB_STEMS,
               90: sets.DRIFT_STEMS,
               91: sets.IDEA_STEMS, 92: sets.POOL_STEMS, 93: sets.GAS_STEMS,
               94: sets.SAC_STEMS, 95: sets.LOOP_STEMS, 96: sets.MAKER_STEMS,
               97: sets.FLUID_STEMS, 98: sets.RH_STEMS, 99: sets.GUT_STEMS,
               100: sets.MUCUS_STEMS}


def solver(n):
    return import_module(f"otk.sheets.posn2561_biology.q{n:02d}")


def draw(n, seed):
    q = generate(f"biology.posn2561_q{n:02d}", Random(seed))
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
    assert shown(1) == "cilium"  # ข
    assert shown(2) == "bud"  # ง
    assert shown(3) == "fat"  # ข
    assert shown(4) == "acid"  # ข
    assert shown(5) == "enter"  # ง
    assert shown(6) == "uphill"  # ค
    assert shown(7) == "second"  # ข
    assert shown(8) == "parting"  # ข
    assert shown(9) == "fat"  # ง
    assert shown(10) == "soy"  # ก
    assert solver(1).paper() == ["ข"]
    assert solver(2).paper() == ["ง"]
    assert solver(3).paper() == ["ข"]
    assert solver(4).paper() == ["ข"]
    assert solver(5).paper() == ["ง"]
    assert solver(6).paper() == ["ค"]
    assert solver(7).paper() == ["ข"]
    assert solver(8).paper() == ["ข"]
    assert solver(9).paper() == ["ง"]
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


def test_the_cilium_and_refuel_plates_draw_what_the_solvers_say():
    assert solver(1).FACTS == cilium.AIRWAY
    assert solver(2).FACTS == cilium.EVENTS
    assert solver(3).FACTS == refuel.FUELS
    assert solver(4).FACTS == refuel.STEPS
    assert solver(5).FACTS == refuel.ROAD
    assert solver(6).FACTS == cilium.PILES
    assert solver(7).FACTS == cilium.POLLEN
    assert solver(8).FACTS == cilium.LINE
    assert solver(9).FACTS == refuel.BLOCKS
    assert solver(10).FACTS == refuel.DRINKS
    assert shown(11) == "sorted"  # -
    assert shown(12) == "later"  # ง
    assert shown(13) == "son_shows"  # ค
    assert shown(14) == "smooth"  # ง
    assert shown(15) == "bald_woman"  # ข
    assert shown(16) == "quarter"  # ง
    assert shown(17) == "dry"  # ก
    assert shown(18) == "no_tsh"  # ค
    assert shown(19) == "night"  # ง
    assert shown(20) == "kidney"  # ค
    assert solver(11).paper() == []
    assert solver(12).paper() == ["ง"]
    assert solver(13).paper() == ["ค"]
    assert solver(14).paper() == ["ง"]
    assert solver(15).paper() == ["ข"]
    assert solver(16).paper() == ["ง"]
    assert solver(17).paper() == ["ก"]
    assert solver(18).paper() == ["ค"]
    assert solver(19).paper() == ["ง"]
    assert solver(20).paper() == ["ค"]


def test_the_cellophane_and_thirst_plates_draw_what_the_solvers_say():
    assert solver(11).FACTS == cellophane.BAGS
    assert solver(12).FACTS == cellophane.HAIRS
    assert solver(13).FACTS == cellophane.SEXES
    assert solver(14).FACTS == cellophane.CHARTS
    assert solver(15).FACTS == cellophane.HEADS
    assert solver(16).FACTS == cellophane.COUPLES
    assert solver(17).FACTS == thirst.WATER
    assert solver(18).FACTS == thirst.AXES
    assert solver(19).FACTS == thirst.WORK
    assert solver(20).FACTS == thirst.LOBE
    assert shown(21) == "nerve"  # ง
    assert shown(22) == "star"  # ก
    assert shown(23) == "bend"  # ก
    assert shown(24) == "skeletal"  # ค
    assert shown(25) == "tuber"  # ข
    assert shown(26) == "green"  # ข
    assert shown(27) == "side"  # ข
    assert shown(28) == "sunk"  # ก
    assert shown(29) == "kidney"  # ก
    assert shown(30) == "collecting"  # ง
    assert solver(21).paper() == ["ง"]
    assert solver(22).paper() == ["ก"]
    assert solver(23).paper() == ["ก"]
    assert solver(24).paper() == ["ค"]
    assert solver(25).paper() == ["ข"]
    assert solver(26).paper() == ["ข"]
    assert solver(27).paper() == ["ข"]
    assert solver(28).paper() == ["ก"]
    assert solver(29).paper() == ["ก"]
    assert solver(30).paper() == ["ง"]


def test_the_letdown_and_disguise_plates_draw_what_the_solvers_say():
    assert solver(21).FACTS == letdown.MILK
    assert solver(22).FACTS == disguise.FRAMES
    assert solver(23).FACTS == letdown.ARMS
    assert solver(24).FACTS == letdown.TISSUES
    assert solver(25).FACTS == disguise.GUISES
    assert solver(26).FACTS == disguise.WALLS
    assert solver(27).FACTS == disguise.ORIGINS
    assert solver(28).FACTS == disguise.PORES
    assert solver(29).FACTS == letdown.SUGAR
    assert solver(30).FACTS == letdown.NEPHRON
    assert shown(31) == "leaf"  # ค
    assert shown(32) == "coil"  # ง
    assert shown(33) == "many"  # ข
    assert shown(34) == "rise"  # ค
    assert shown(35) == "less_sodium"  # ก
    assert shown(36) == "pupil"  # ง
    assert shown(37) == "s_second"  # ข
    assert shown(38) == "exit"  # ง
    assert shown(39) == "endorphin"  # ค
    assert shown(40) == "whole"  # ง
    assert solver(31).paper() == ["ค"]
    assert solver(32).paper() == ["ง"]
    assert solver(33).paper() == ["ข"]
    assert solver(34).paper() == ["ค"]
    assert solver(35).paper() == ["ก"]
    assert solver(36).paper() == ["ง"]
    assert solver(37).paper() == ["ข"]
    assert solver(38).paper() == ["ง"]
    assert solver(39).paper() == ["ค"]
    assert solver(40).paper() == ["ง"]


def test_the_oxalate_and_gateway_plates_draw_what_the_solvers_say():
    assert solver(31).FACTS == oxalate.STONE
    assert solver(32).FACTS == oxalate.KEEPERS
    assert solver(33).FACTS == gateway.NEURONS
    assert solver(34).FACTS == gateway.MOMENTS
    assert solver(35).FACTS == gateway.DRUGS
    assert solver(36).FACTS == oxalate.SIGNS
    assert solver(37).FACTS == gateway.CHAIN
    assert solver(38).FACTS == oxalate.EYE
    assert solver(39).FACTS == gateway.KEYS
    assert solver(40).FACTS == oxalate.TONGUES
    assert shown(41) == "yeast"  # ค
    assert shown(42) == "pond"  # ค
    assert shown(43) == "swim"  # ก
    assert shown(44) == "cone"  # ค
    assert shown(45) == "moss"  # ข
    assert shown(46) == "half"  # ค
    assert shown(47) == "jelly"  # ง
    assert shown(48) == "star"  # ข
    assert shown(49) == "tip"  # ค
    assert shown(50) == "ring"  # ค
    assert solver(41).paper() == ["ค"]
    assert solver(42).paper() == ["ค"]
    assert solver(43).paper() == ["ก"]
    assert solver(44).paper() == ["ค"]
    assert solver(45).paper() == ["ข"]
    assert solver(46).paper() == ["ค"]
    assert solver(47).paper() == ["ง"]
    assert solver(48).paper() == ["ข"]
    assert solver(49).paper() == ["ค"]
    assert solver(50).paper() == ["ค"]


def test_the_zoospore_and_conifer_plates_draw_what_the_solvers_say():
    assert solver(41).FACTS == zoospore.CELLS
    assert solver(42).FACTS == zoospore.HOMES
    assert solver(43).FACTS == zoospore.SPORES
    assert solver(44).FACTS == conifer.PLANTS
    assert solver(45).FACTS == conifer.KEY
    assert solver(46).FACTS == zoospore.SLICES
    assert solver(47).FACTS == zoospore.ANIMALS
    assert solver(48).FACTS == conifer.TREE
    assert solver(49).FACTS == conifer.TWIG
    assert solver(50).FACTS == conifer.ORGANS
    assert shown(51) == "join"  # ง
    assert shown(52) == "egg"  # ค
    assert shown(53) == "aggregate"  # ข
    assert shown(54) == "cytokinin"  # ค
    assert shown(55) == "tendril"  # ข
    assert shown(56) == "green"  # ค
    assert shown(57) == "gas_in"  # ข
    assert shown(58) == "drip"  # ข
    assert shown(59) == "near"  # ง
    assert shown(60) == "vessel"  # ค
    assert solver(51).paper() == ["ง"]
    assert solver(52).paper() == ["ค"]
    assert solver(53).paper() == ["ข"]
    assert solver(54).paper() == ["ค"]
    assert solver(55).paper() == ["ข"]
    assert solver(56).paper() == ["ค"]
    assert solver(57).paper() == ["ข"]
    assert solver(58).paper() == ["ข"]
    assert solver(59).paper() == ["ง"]
    assert solver(60).paper() == ["ค"]


def test_the_carpel_and_waterweed_plates_draw_what_the_solvers_say():
    assert solver(51).FACTS == carpel.CYCLE
    assert solver(52).FACTS == carpel.OVULE
    assert solver(53).FACTS == carpel.FRUITS
    assert solver(54).FACTS == carpel.HORMONES
    assert solver(55).FACTS == carpel.MOVES
    assert solver(56).FACTS == waterweed.LAMPS
    assert solver(57).FACTS == waterweed.TRADE
    assert solver(58).FACTS == waterweed.FIELDS
    assert solver(59).FACTS == waterweed.JARS
    assert solver(60).FACTS == waterweed.PIPES
    assert shown(61) == "bare"  # ข
    assert shown(62) == "gale"  # ข
    assert shown(63) == "lh"  # ข
    assert shown(64) == "icsi"  # ค
    assert shown(65) == "many_ripe"  # ก
    assert shown(66) == "split"  # ข
    assert shown(67) == "same"  # ข
    assert shown(68) == "villi"  # ง
    assert shown(69) == "amnion"  # ง
    assert shown(70) == "litter"  # ค
    assert solver(61).paper() == ["ข"]
    assert solver(62).paper() == ["ข"]
    assert solver(63).paper() == ["ข"]
    assert solver(64).paper() == ["ค"]
    assert solver(65).paper() == ["ก"]
    assert solver(66).paper() == ["ข"]
    assert solver(67).paper() == ["ข"]
    assert solver(68).paper() == ["ง"]
    assert solver(69).paper() == ["ง"]
    assert solver(70).paper() == ["ค"]


def test_the_lignin_and_follicle_plates_draw_what_the_solvers_say():
    assert solver(61).FACTS == lignin.WALLS
    assert solver(62).FACTS == lignin.LEAVES
    assert solver(63).FACTS == follicle.MONTH
    assert solver(64).FACTS == follicle.HELP
    assert solver(65).FACTS == follicle.OVARIES
    assert solver(66).FACTS == lignin.STAGES
    assert solver(67).FACTS == lignin.GROWTH
    assert solver(68).FACTS == follicle.PLACENTA
    assert solver(69).FACTS == follicle.EGG
    assert solver(70).FACTS == lignin.CHAINS
    assert shown(71) == "kinds"  # ค
    assert shown(72) == "even"  # ข
    assert shown(73) == "carbon"  # ค
    assert shown(74) == "sky"  # ค
    assert shown(75) == "paddy"  # ข
    assert shown(76) == "whale"  # ข
    assert shown(77) == "pure"  # ค
    assert shown(78) == "mixed"  # ค
    assert shown(79) == "second"  # ก
    assert shown(80) == "both"  # ข
    assert solver(71).paper() == ["ค"]
    assert solver(72).paper() == ["ข"]
    assert solver(73).paper() == ["ค"]
    assert solver(74).paper() == ["ค"]
    assert solver(75).paper() == ["ข"]
    assert solver(76).paper() == ["ข"]
    assert solver(77).paper() == ["ค"]
    assert solver(78).paper() == ["ค"]
    assert solver(79).paper() == ["ก"]
    assert solver(80).paper() == ["ข"]


def test_the_sulphur_and_peapod_plates_draw_what_the_solvers_say():
    assert solver(71).FACTS == sulphur.COUNTS
    assert solver(72).FACTS == sulphur.MAPS
    assert solver(73).FACTS == sulphur.TRAVEL
    assert solver(74).FACTS == sulphur.STORES
    assert solver(75).FACTS == sulphur.SOURCES
    assert solver(76).FACTS == peapod.SIGNALS
    assert solver(77).FACTS == peapod.STEPS
    assert solver(78).FACTS == peapod.LOCI
    assert solver(79).FACTS == peapod.PEAS
    assert solver(80).FACTS == peapod.CROSSES
    assert shown(81) == "two"  # ก
    assert shown(82) == "cc"  # ข
    assert shown(83) == "blend"  # ง
    assert shown(84) == "many"  # ง
    assert shown(85) == "sugar"  # ข
    assert shown(86) == "begin"  # ง
    assert shown(87) == "cut"  # ค
    assert shown(88) == "full"  # ข
    assert shown(89) == "arm_fin"  # ง
    assert shown(90) == "disaster"  # ก
    assert solver(81).paper() == ["ก"]
    assert solver(82).paper() == ["ข"]
    assert solver(83).paper() == ["ง"]
    assert solver(84).paper() == ["ง"]
    assert solver(85).paper() == ["ข"]
    assert solver(86).paper() == ["ง"]
    assert solver(87).paper() == ["ค"]
    assert solver(88).paper() == ["ข"]
    assert solver(89).paper() == ["ง"]
    assert solver(90).paper() == ["ก"]


def test_the_helix_and_snapdragon_plates_draw_what_the_solvers_say():
    assert solver(81).FACTS == snapdragon.GAMETES
    assert solver(82).FACTS == snapdragon.SQUARES
    assert solver(83).FACTS == snapdragon.FLOWERS
    assert solver(84).FACTS == helix.RABBITS
    assert solver(85).FACTS == helix.STRAND
    assert solver(86).FACTS == helix.CODONS
    assert solver(87).FACTS == helix.ENZYMES
    assert solver(88).FACTS == helix.TUBES
    assert solver(89).FACTS == snapdragon.LIMBS
    assert solver(90).FACTS == snapdragon.CHANGES
    assert shown(91) == "slip"  # ข
    assert shown(92) == "half"  # ข
    assert shown(93) == "earthworm"  # ก
    assert shown(94) == "bird_sac"  # ง
    assert shown(95) == "open"  # ข
    assert shown(96) == "kidney"  # ก
    assert shown(97) == "lymph"  # ง
    assert shown(98) == "second"  # ค
    assert shown(99) == "tube"  # ง
    assert shown(100) == "steroid"  # ค
    assert solver(91).paper() == ["ข"]
    assert solver(92).paper() == ["ข"]
    assert solver(93).paper() == ["ก"]
    assert solver(94).paper() == ["ง"]
    assert solver(95).paper() == ["ข"]
    assert solver(96).paper() == ["ก"]
    assert solver(97).paper() == ["ง"]
    assert solver(98).paper() == ["ค"]
    assert solver(99).paper() == ["ง"]
    assert solver(100).paper() == ["ค"]


def test_the_giraffe_and_plasma_plates_draw_what_the_solvers_say():
    assert solver(91).FACTS == giraffe.IDEAS
    assert solver(92).FACTS == giraffe.POOLS
    assert solver(93).FACTS == giraffe.BREATHERS
    assert solver(94).FACTS == plasma.AIRWAYS
    assert solver(95).FACTS == giraffe.LOOPS
    assert solver(96).FACTS == plasma.MAKERS
    assert solver(97).FACTS == plasma.FLUIDS
    assert solver(98).FACTS == plasma.RHESUS
    assert solver(99).FACTS == giraffe.GUTS
    assert solver(100).FACTS == plasma.LININGS
