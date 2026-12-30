"""POSN 2564 biology: solvers against the paper, stems re-read, and the plates' specs."""

from collections import Counter
from importlib import import_module
from random import Random

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures.registry import diagram_path
from otk.sets._support import sinew_diagrams as sinew
from otk.sets._support import frogling_diagrams as frogling
from otk.sets._support import mosaic_diagrams as mosaic
from otk.sets._support import allele_diagrams as allele
from otk.sets._support import streak_diagrams as streak
from otk.sets._support import detritus_diagrams as detritus
from otk.sets._support import sieve_diagrams as sieve
from otk.sets._support import zona_diagrams as zona
from otk.sets._support import phloem_diagrams as phloem
from otk.sets._support import stroma_diagrams as stroma
from otk.sets._support import chimera_diagrams as chimera
from otk.sets._support import polyp_diagrams as polyp
from otk.sets._support import ganglion_diagrams as ganglion
from otk.sets._support import spore_diagrams as spore
from otk.sets._support import husk_diagrams as husk
from otk.sets._support import tendril_diagrams as tendril
from otk.sets._support import canal_diagrams as canal
from otk.sets._support import carrier_diagrams as carrier
from otk.sets._support import assay_diagrams as assay
from otk.sets._support import bristle_diagrams as bristle
from otk.sets.biology.olympiad import posn2564 as sets

NUMBERS = tuple(range(1, 101))
FAMILIES = (assay.SORTED_PLATES, assay.TUBE_PANELS, assay.LANE_PLATES,
            assay.SPROUT_PANELS, assay.RESULT_PANELS, bristle.SECTION_PANELS,
            bristle.CHAIN_PANELS, bristle.GIANT_PANELS, bristle.KIND_PANELS,
            bristle.ENDOSPERM_PANELS,
            canal.GUT_PLATES, canal.CHAMBER_PLATES, canal.STEP_PANELS,
            canal.BREATH_PANELS, canal.VESSEL_PLATES, carrier.UPTAKE_PANELS,
            carrier.STALK_PANELS, carrier.SON_PANELS, carrier.PEOPLE_PANELS,
            carrier.DEFENDER_PANELS,
            husk.WAKER_PANELS, husk.SHOWY_PANELS, husk.STAGE_PANELS,
            husk.FRUIT_PANELS, husk.ANTHER_PLATES, tendril.CURVE_PLATES,
            tendril.MOVE_PANELS, tendril.SHOOT_PANELS, tendril.STRESS_PANELS,
            tendril.NEURON_PLATES,
            ganglion.SYNAPSE_PANELS, ganglion.CORD_PLATES, ganglion.PUPIL_PANELS,
            ganglion.NERVE_PANELS, ganglion.TRACE_PANELS, spore.SPEECH_PLATES,
            spore.MIDLINE_PLATES, spore.CELL_PANELS, spore.SPORE_PANELS,
            spore.PLAN_PANELS,
            chimera.FILTER_PANELS, chimera.ION_PANELS, chimera.WATER_PANELS,
            chimera.PHAGE_PANELS, chimera.MESSAGE_PANELS, polyp.PROTIST_PANELS,
            polyp.PART_PANELS, polyp.HYDRA_PANELS, polyp.CHILL_PANELS,
            polyp.PIPE_PANELS,
            phloem.CUT_PANELS, phloem.LEAF_PANELS, phloem.GROWTH_PANELS,
            phloem.CURVE_PANELS, phloem.WOOD_PLATES, stroma.PLASMID_PANELS,
            stroma.COPY_PANELS, stroma.LIGHT_PLATES, stroma.CYCLE_PLATES,
            stroma.SUGAR_PANELS,
            sieve.BAST_PLATES, sieve.FLOW_PANELS, sieve.PSI_PANELS,
            sieve.LANE_PANELS, sieve.SIGNAL_PANELS, zona.AGE_PANELS,
            zona.SPERM_PLATES, zona.COAT_PLATES, zona.LAYER_PLATES,
            zona.SAC_PLATES,
            streak.STREAK_PLATES, streak.CATCH_PANELS, streak.SURVIVAL_PANELS,
            streak.LOGISTIC_PLATES, streak.LICK_PANELS, detritus.EATER_PANELS,
            detritus.PARTNER_PANELS, detritus.BARRIER_PANELS, detritus.LEARNING_PANELS,
            detritus.MIX_PANELS,
            mosaic.COUNT_PANELS, mosaic.PARTING_PANELS, mosaic.CROSS_PANELS,
            mosaic.COIN_PANELS, mosaic.TRAIT_PANELS, allele.BLOOD_PANELS,
            allele.FLOWER_PANELS, allele.YOUNG_PANELS, allele.VIRUS_PANELS,
            allele.SHIFT_PANELS,
            sinew.CHANGE_PANELS, sinew.ROCK_PLATES, sinew.MUSCLE_PLATES,
            sinew.MOVER_PANELS, sinew.HOUR_PANELS, frogling.ENTRY_PANELS,
            frogling.STEROID_PLATES, frogling.TARGET_PANELS, frogling.ACID_PLATES,
            frogling.TADPOLE_PANELS)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: The stems each question's cases use.
PANEL_STEMS = {1: sets.SORTED_STEMS, 2: sets.TUBE_STEMS, 3: sets.SECTION_STEMS,
               4: sets.STOPPER_STEMS, 5: sets.BLOT_STEMS, 6: sets.SPROUT_STEMS,
               7: sets.GIANT_STEMS, 8: sets.KIND_STEMS, 9: sets.ENDOSPERM_STEMS,
               10: sets.RESULT_STEMS,
               11: sets.UPTAKE_STEMS, 12: sets.STALK_STEMS, 13: sets.SON_STEMS,
               14: sets.GUT_STEMS, 15: sets.CHAMBER_STEMS, 16: sets.PEOPLE_STEMS,
               17: sets.STEP_STEMS, 18: sets.BREATH_STEMS, 19: sets.VESSEL_STEMS,
               20: sets.DEFENDER_STEMS,
               21: sets.CURVE_STEMS, 22: sets.WAKER_STEMS, 23: sets.NASTIC_STEMS,
               24: sets.SHOOT_STEMS, 25: sets.SHOWY_STEMS, 26: sets.STRESS_STEMS,
               27: sets.STAGE_STEMS, 28: sets.FRUIT_STEMS, 29: sets.ANTHER_STEMS,
               30: sets.NEURON_STEMS,
               31: sets.SYNAPSE_STEMS, 32: sets.CORD_STEMS, 33: sets.PUPIL_STEMS,
               34: sets.SPEECH_STEMS, 35: sets.NERVE_STEMS, 36: sets.MIDLINE_STEMS,
               37: sets.TRACE_STEMS, 38: sets.GERM_STEMS, 39: sets.SPORE_STEMS,
               40: sets.PLAN_STEMS,
               41: sets.PROTIST_STEMS, 42: sets.PART_STEMS, 43: sets.HYDRA_STEMS,
               44: sets.CHILL_STEMS, 45: sets.FILTER_STEMS, 46: sets.ION_STEMS,
               47: sets.WATER_STEMS, 48: sets.PHAGE_STEMS, 49: sets.MESSAGE_STEMS,
               50: sets.PIPE_STEMS,
               51: sets.PLASMID_STEMS, 52: sets.COPY_STEMS, 53: sets.CUT_STEMS,
               54: sets.LEAF_STEMS, 55: sets.GROWTH_STEMS, 56: sets.LIGHT_STEMS,
               57: sets.CYCLE_STEMS, 58: sets.SUGAR_STEMS, 59: sets.WARMING_STEMS,
               60: sets.WOOD_STEMS,
               61: sets.BAST_STEMS, 62: sets.FLOW_STEMS, 63: sets.PSI_STEMS,
               64: sets.LANE_STEMS, 65: sets.SIGNAL_STEMS, 66: sets.AGE_STEMS,
               67: sets.PART_OF_SPERM_STEMS, 68: sets.COAT_STEMS, 69: sets.LAYER_STEMS,
               70: sets.SAC_STEMS,
               71: sets.STREAK_STEMS, 72: sets.CATCH_STEMS, 73: sets.SURVIVAL_STEMS,
               74: sets.LOGISTIC_STEMS, 75: sets.LICK_STEMS, 76: sets.EATER_STEMS,
               77: sets.PARTNER_STEMS, 78: sets.BARRIER_STEMS, 79: sets.LEARNING_STEMS,
               80: sets.MIX_STEMS,
               81: sets.COUNT_STEMS, 82: sets.PARTING_STEMS, 83: sets.CROSS_STEMS,
               84: sets.COIN_STEMS, 85: sets.TRAIT_STEMS, 86: sets.BLOOD_ALLELE_STEMS,
               87: sets.FLOWER_STEMS, 88: sets.YOUNG_STEMS, 89: sets.VIRUS_STEMS,
               90: sets.SHIFT_STEMS,
               91: sets.CHANGE_STEMS, 92: sets.ROCK_STEMS, 93: sets.MUSCLE_STEMS,
               94: sets.MOVER_STEMS, 95: sets.HOUR_STEMS, 96: sets.ENTRY_STEMS,
               97: sets.ORGANELLE_STEMS, 98: sets.TARGET_STEMS, 99: sets.ACID_STEMS,
               100: sets.TADPOLE_STEMS}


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
    assert shown(11) == "active"  # ข
    assert shown(12) == "three"  # ค
    assert shown(13) == "together"  # ง
    assert shown(14) == "small"  # ง
    assert shown(15) == "rumen"  # ก
    assert shown(16) == "bald_man"  # ข
    assert shown(17) == "starch"  # ก
    assert shown(18) == "frog"  # ก
    assert shown(19) == "lung_vein"  # ค
    assert shown(20) == "helper"  # ค
    assert solver(11).paper() == ["ข"]
    assert solver(12).paper() == ["ค"]
    assert solver(13).paper() == ["ง"]
    assert solver(14).paper() == ["ง"]
    assert solver(15).paper() == ["ก"]
    assert solver(16).paper() == ["ข"]
    assert solver(17).paper() == ["ก"]
    assert solver(18).paper() == ["ก"]
    assert solver(19).paper() == ["ค"]
    assert solver(20).paper() == ["ค"]


def test_the_canal_and_carrier_plates_draw_what_the_solvers_say():
    assert solver(11).FACTS == carrier.UPTAKES
    assert solver(12).FACTS == carrier.STALKS
    assert solver(13).FACTS == carrier.SONS
    assert solver(14).FACTS == canal.GUT
    assert solver(15).FACTS == canal.CHAMBERS
    assert solver(16).FACTS == carrier.PEOPLE
    assert solver(17).FACTS == canal.STEPS
    assert solver(18).FACTS == canal.BREATHS
    assert solver(19).FACTS == canal.VESSELS
    assert solver(20).FACTS == carrier.DEFENDERS
    assert shown(21) == "second"  # ง
    assert shown(22) == "fire"  # ข
    assert shown(23) == "mimosa"  # ง
    assert shown(24) == "side"  # ง
    assert shown(25) == "bougainvillea"  # ก
    assert shown(26) == "cold"  # ง
    assert shown(27) == "ripe"  # ข
    assert shown(28) == "lotus"  # ข
    assert shown(29) == "mother"  # ข
    assert shown(30) == "axon"  # ก
    assert solver(21).paper() == ["ง"]
    assert solver(22).paper() == ["ข"]
    assert solver(23).paper() == ["ง"]
    assert solver(24).paper() == ["ง"]
    assert solver(25).paper() == ["ก"]
    assert solver(26).paper() == ["ง"]
    assert solver(27).paper() == ["ข"]
    assert solver(28).paper() == ["ข"]
    assert solver(29).paper() == ["ข"]
    assert solver(30).paper() == ["ก"]


def test_the_husk_and_tendril_plates_draw_what_the_solvers_say():
    assert solver(21).FACTS == tendril.CURVE
    assert solver(22).FACTS == husk.WAKERS
    assert solver(23).FACTS == tendril.MOVES
    assert solver(24).FACTS == tendril.SHOOTS
    assert solver(25).FACTS == husk.SHOWY
    assert solver(26).FACTS == tendril.STRESSES
    assert solver(27).FACTS == husk.STAGES
    assert solver(28).FACTS == husk.FRUITS
    assert solver(29).FACTS == husk.ANTHER
    assert solver(30).FACTS == tendril.NEURON
    assert shown(31) == "no_enzyme"  # ค
    assert shown(32) == "white"  # ข
    assert shown(33) == "calm"  # ง
    assert shown(34) == "front"  # ก
    assert shown(35) == "hearing"  # ง
    assert shown(36) == "medulla"  # ข
    assert shown(37) == "rod"  # ค
    assert shown(38) == "phage"  # ข
    assert shown(39) == "mould"  # ค
    assert shown(40) == "crab"  # ก
    assert solver(31).paper() == ["ค"]
    assert solver(32).paper() == ["ข"]
    assert solver(33).paper() == ["ง"]
    assert solver(34).paper() == ["ก"]
    assert solver(35).paper() == ["ง"]
    assert solver(36).paper() == ["ข"]
    assert solver(37).paper() == ["ค"]
    assert solver(38).paper() == ["ข"]
    assert solver(39).paper() == ["ค"]
    assert solver(40).paper() == ["ก"]


def test_the_ganglion_and_spore_plates_draw_what_the_solvers_say():
    assert solver(31).FACTS == ganglion.SYNAPSES
    assert solver(32).FACTS == ganglion.CORD
    assert solver(33).FACTS == ganglion.PUPILS
    assert solver(34).FACTS == spore.SPEECH
    assert solver(35).FACTS == ganglion.NERVES
    assert solver(36).FACTS == spore.MIDLINE
    assert solver(37).FACTS == ganglion.TRACES
    assert solver(38).FACTS == spore.CELLS
    assert solver(39).FACTS == spore.SPORES
    assert solver(40).FACTS == spore.PLANS
    assert shown(41) == "termite"  # ค
    assert shown(42) == "shoot"  # ค
    assert shown(43) == "sexual"  # ข
    assert shown(44) == "skin"  # ง
    assert shown(45) == "blocked"  # ก
    assert shown(46) == "potassium"  # ง
    assert shown(47) == "thirsty"  # ข
    assert shown(48) == "pure_a"  # ข
    assert shown(49) == "load"  # ง
    assert shown(50) == "sieve"  # ก
    assert solver(41).paper() == ["ค"]
    assert solver(42).paper() == ["ค"]
    assert solver(43).paper() == ["ข"]
    assert solver(44).paper() == ["ง"]
    assert solver(45).paper() == ["ก"]
    assert solver(46).paper() == ["ง"]
    assert solver(47).paper() == ["ข"]
    assert solver(48).paper() == ["ข"]
    assert solver(49).paper() == ["ง"]
    assert solver(50).paper() == ["ก"]


def test_the_chimera_and_polyp_plates_draw_what_the_solvers_say():
    assert solver(41).FACTS == polyp.PROTISTS
    assert solver(42).FACTS == polyp.PARTS
    assert solver(43).FACTS == polyp.HYDRAS
    assert solver(44).FACTS == polyp.CHILLS
    assert solver(45).FACTS == chimera.FILTERS
    assert solver(46).FACTS == chimera.IONS
    assert solver(47).FACTS == chimera.WATERS
    assert solver(48).FACTS == chimera.PHAGES
    assert solver(49).FACTS == chimera.MESSAGES
    assert solver(50).FACTS == polyp.PIPES
    assert shown(51) == "enter"  # ข
    assert shown(52) == "cell"  # ค
    assert shown(53) == "mono_root"  # ก
    assert shown(54) == "floating"  # ค
    assert shown(55) == "wider"  # ค
    assert shown(56) == "water"  # ก
    assert shown(57) == "gal"  # ข
    assert shown(58) == "sucrose"  # ค
    assert shown(59) == "cool"  # ก
    assert shown(60) == "store"  # ข
    assert solver(51).paper() == ["ข"]
    assert solver(52).paper() == ["ค"]
    assert solver(53).paper() == ["ก"]
    assert solver(54).paper() == ["ค"]
    assert solver(55).paper() == ["ค"]
    assert solver(56).paper() == ["ก"]
    assert solver(57).paper() == ["ข"]
    assert solver(58).paper() == ["ค"]
    assert solver(59).paper() == ["ก"]
    assert solver(60).paper() == ["ข"]


def test_the_phloem_and_stroma_plates_draw_what_the_solvers_say():
    assert solver(51).FACTS == stroma.PLASMIDS
    assert solver(52).FACTS == stroma.COPIES
    assert solver(53).FACTS == phloem.CUTS
    assert solver(54).FACTS == phloem.LEAVES
    assert solver(55).FACTS == phloem.GROWTHS
    assert solver(56).FACTS == stroma.LIGHTS
    assert solver(57).FACTS == stroma.CYCLE
    assert solver(58).FACTS == stroma.SUGARS
    assert solver(59).FACTS == phloem.CURVES
    assert solver(60).FACTS == phloem.WOOD
    assert shown(61) == "fibre"  # ข
    assert shown(62) == "spring"  # ก
    assert shown(63) == "firm"  # ค
    assert shown(64) == "primary"  # ง
    assert shown(65) == "hcg"  # ข
    assert shown(66) == "blastocyst"  # ข
    assert shown(67) == "nucleus"  # ง
    assert shown(68) == "zona"  # ก
    assert shown(69) == "rod"  # ข
    assert shown(70) == "chorion"  # ก
    assert solver(61).paper() == ["ข"]
    assert solver(62).paper() == ["ก"]
    assert solver(63).paper() == ["ค"]
    assert solver(64).paper() == ["ง"]
    assert solver(65).paper() == ["ข"]
    assert solver(66).paper() == ["ข"]
    assert solver(67).paper() == ["ง"]
    assert solver(68).paper() == ["ก"]
    assert solver(69).paper() == ["ข"]
    assert solver(70).paper() == ["ก"]


def test_the_sieve_and_zona_plates_draw_what_the_solvers_say():
    assert solver(61).FACTS == sieve.BAST
    assert solver(62).FACTS == sieve.FLOWS
    assert solver(63).FACTS == sieve.WATERS
    assert solver(64).FACTS == sieve.LANES
    assert solver(65).FACTS == sieve.SIGNALS
    assert solver(66).FACTS == zona.AGES
    assert solver(67).FACTS == zona.SPERM
    assert solver(68).FACTS == zona.COATS
    assert solver(69).FACTS == zona.LAYERS
    assert solver(70).FACTS == zona.SACS
    assert shown(71) == "middle"  # ง
    assert shown(72) == "hundred"  # ข
    assert shown(73) == "early"  # ค
    assert shown(74) == "slowing"  # ก
    assert shown(75) == "more"  # ก
    assert shown(76) == "worm"  # ข
    assert shown(77) == "bee"  # ข
    assert shown(78) == "sea"  # ค
    assert shown(79) == "pair"  # ง
    assert shown(80) == "mixed"  # ก
    assert solver(71).paper() == ["ง"]
    assert solver(72).paper() == ["ข"]
    assert solver(73).paper() == ["ค"]
    assert solver(74).paper() == ["ก"]
    assert solver(75).paper() == ["ก"]
    assert solver(76).paper() == ["ข"]
    assert solver(77).paper() == ["ข"]
    assert solver(78).paper() == ["ค"]
    assert solver(79).paper() == ["ง"]
    assert solver(80).paper() == ["ก"]


def test_the_streak_and_detritus_plates_draw_what_the_solvers_say():
    assert solver(71).FACTS == streak.STREAK
    assert solver(72).FACTS == streak.CATCHES
    assert solver(73).FACTS == streak.SURVIVAL
    assert solver(74).FACTS == streak.LOGISTIC
    assert solver(75).FACTS == streak.LICKS
    assert solver(76).FACTS == detritus.EATERS
    assert solver(77).FACTS == detritus.PARTNERS
    assert solver(78).FACTS == detritus.BARRIERS
    assert solver(79).FACTS == detritus.LEARNINGS
    assert solver(80).FACTS == detritus.MIXES
    assert shown(81) == "hidden"  # ข
    assert shown(82) == "homologs"  # ข
    assert shown(83) == "first"  # ค
    assert shown(84) == "both"  # ข
    assert shown(85) == "free"  # ง
    assert shown(86) == "hidden"  # ข
    assert shown(87) == "blend"  # ก
    assert shown(88) == "parent"  # ง
    assert shown(89) == "corona"  # ก
    assert shown(90) == "river"  # ง
    assert solver(81).paper() == ["ข"]
    assert solver(82).paper() == ["ข"]
    assert solver(83).paper() == ["ค"]
    assert solver(84).paper() == ["ข"]
    assert solver(85).paper() == ["ง"]
    assert solver(86).paper() == ["ข"]
    assert solver(87).paper() == ["ก"]
    assert solver(88).paper() == ["ง"]
    assert solver(89).paper() == ["ก"]
    assert solver(90).paper() == ["ง"]


def test_the_mosaic_and_allele_plates_draw_what_the_solvers_say():
    assert solver(81).FACTS == mosaic.COUNTS
    assert solver(82).FACTS == mosaic.PARTINGS
    assert solver(83).FACTS == mosaic.CROSSES
    assert solver(84).FACTS == mosaic.COINS
    assert solver(85).FACTS == mosaic.TRAITS
    assert solver(86).FACTS == allele.BLOOD
    assert solver(87).FACTS == allele.FLOWERS
    assert solver(88).FACTS == allele.YOUNG
    assert solver(89).FACTS == allele.VIRUSES
    assert solver(90).FACTS == allele.SHIFTS
    assert shown(91) == "arm"  # ง
    assert shown(92) == "trilobite"  # ง
    assert shown(93) == "tendon"  # ข
    assert shown(94) == "arm"  # ก
    assert shown(95) == "run"  # ข
    assert shown(96) == "steroid"  # ง
    assert shown(97) == "smooth"  # ง
    assert shown(98) == "prolactin"  # ค
    assert shown(99) == "duodenum"  # ค
    assert shown(100) == "removed"  # ก
    assert solver(91).paper() == ["ง"]
    assert solver(92).paper() == ["ง"]
    assert solver(93).paper() == ["ข"]
    assert solver(94).paper() == ["ก"]
    assert solver(95).paper() == ["ข"]
    assert solver(96).paper() == ["ง"]
    assert solver(97).paper() == ["ง"]
    assert solver(98).paper() == ["ค"]
    assert solver(99).paper() == ["ค"]
    assert solver(100).paper() == ["ก"]


def test_the_sinew_and_frogling_plates_draw_what_the_solvers_say():
    assert solver(91).FACTS == sinew.CHANGES
    assert solver(92).FACTS == sinew.ROCKS
    assert solver(93).FACTS == sinew.MUSCLE
    assert solver(94).FACTS == sinew.NERVES
    assert solver(95).FACTS == sinew.HOURS
    assert solver(96).FACTS == frogling.ENTRY
    assert solver(97).FACTS == frogling.CELL
    assert solver(98).FACTS == frogling.TARGETS
    assert solver(99).FACTS == frogling.GUT
    assert solver(100).FACTS == frogling.TADPOLES
