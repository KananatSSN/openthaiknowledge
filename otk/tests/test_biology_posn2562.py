"""POSN 2562 biology: solvers against the paper, stems re-read, and the plates' specs."""

from collections import Counter
from importlib import import_module
from random import Random

import pytest
from PIL import Image

from otk.core import generate
from otk.pictures.registry import diagram_path
from otk.sets._support import crawler_diagrams as crawler
from otk.sets._support import messenger_diagrams as messenger
from otk.sets._support import punnett_diagrams as punnett
from otk.sets._support import hybrid_diagrams as hybrid
from otk.sets._support import taiga_diagrams as taiga
from otk.sets._support import trapline_diagrams as trapline
from otk.sets._support import guttation_diagrams as guttation
from otk.sets._support import nursery_diagrams as nursery
from otk.sets._support import shuttle_diagrams as shuttle
from otk.sets._support import lamella_diagrams as lamella
from otk.sets._support import renal_diagrams as renal
from otk.sets._support import codex_diagrams as codex
from otk.sets._support import axon_diagrams as axon
from otk.sets._support import spawn_diagrams as spawn
from otk.sets._support import orchard_diagrams as orchard
from otk.sets._support import quiver_diagrams as quiver
from otk.sets._support import patchwork_diagrams as patchwork
from otk.sets._support import villus_diagrams as villus
from otk.sets._support import glycan_diagrams as glycan
from otk.sets._support import lysosome_diagrams as lysosome
from otk.sets.biology.olympiad import posn2562 as sets

NUMBERS = tuple(range(1, 101))
FAMILIES = (lysosome.ROUTE_PLATES, lysosome.COAT_PLATES, lysosome.STAGE_PANELS,
            lysosome.CHAIN_PLATES, lysosome.JOB_PANELS, glycan.FATE_PANELS,
            glycan.CHROMATID_PANELS, glycan.CHAIN_PANELS, glycan.BEAKER_PANELS,
            glycan.LIPID_PANELS,
            patchwork.FAMILY_PANELS, patchwork.EAR_PANELS, patchwork.SKIN_PANELS,
            patchwork.SPOT_PANELS, villus.TUBE_PANELS, villus.VILLUS_PLATES,
            villus.CUTTER_PANELS, villus.JAR_PANELS, villus.MEETING_PANELS,
            villus.VESSEL_PANELS,
            orchard.OVARY_PANELS, orchard.SHARE_PANELS, orchard.MANGO_PLATES,
            orchard.STORE_PANELS, quiver.TRACE_PANELS, quiver.MIMOSA_PLATES,
            quiver.SIGNAL_PANELS, quiver.SPRAY_PANELS, quiver.HEIGHT_PANELS,
            quiver.CUT_PANELS,
            axon.CHAIN_ROUTE_PANELS, axon.AXON_PANELS, axon.GAP_PANELS,
            axon.CORD_PANELS, axon.SENSE_PANELS, axon.DARK_PANELS,
            spawn.EAR_PLATES, spawn.GENOME_PANELS, spawn.FLASK_PANELS,
            spawn.MUSHROOM_PLATES,
            renal.PARTICLE_PANELS, renal.DUCT_PANELS, renal.BLOOD_PANELS,
            renal.SALT_PLATES, codex.CYCLE_PLATES, codex.YOUNG_PANELS,
            codex.SKIN_KIND_PANELS, codex.CODON_PLATES, codex.COPIER_PANELS,
            codex.HEAT_PANELS,
            shuttle.ENTRY_PANELS, shuttle.SLICE_PANELS, shuttle.CELERY_PLATES,
            shuttle.ARM_PANELS, lamella.ADDRESS_PLATES, lamella.FLOW_PANELS,
            lamella.SUGAR_PANELS, lamella.CLOCK_PANELS, lamella.DYE_PANELS,
            lamella.CLIMB_PANELS,
            guttation.POT_PANELS, guttation.PORE_DAY_PANELS, guttation.JUICE_PANELS,
            nursery.SWIMMER_PANELS, nursery.PAINT_PANELS, nursery.LIFETIME_PLATES,
            nursery.MEN_PANELS, nursery.STRIP_PLATES, nursery.EARLY_PANELS,
            nursery.WAITING_PANELS,
            taiga.TREE_PANELS, taiga.LAKE_PLATES, taiga.GROWTH_PANELS,
            taiga.ALIVE_PANELS, taiga.ROCK_PLATES, taiga.YIELD_PANELS,
            trapline.ROD_PANELS, trapline.TRAP_PANELS, trapline.SALMON_PLATES,
            trapline.BENCH_PLATES,
            punnett.BAG_PANELS, punnett.SQUARE_PANELS, punnett.TRAY_PANELS,
            punnett.MARKED_PANELS, punnett.GRAIN_PANELS, hybrid.SKULL_PANELS,
            hybrid.CHILD_PANELS, hybrid.SLOT_PANELS, hybrid.SPIKE_PANELS,
            hybrid.HYBRID_PANELS,
            crawler.YOUNG_DNA_PANELS, crawler.SET_PANELS, crawler.GULLET_PLATES,
            crawler.POSE_PANELS, crawler.WORM_PLATES, messenger.SENDER_PLATES,
            messenger.WAITING_PLATES, messenger.EVENING_PANELS, messenger.SUGAR_MAP_PLATES,
            messenger.ANSWER_PLATES)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: The stems each question's cases use.
PANEL_STEMS = {1: sets.ROUTE_STEMS, 2: sets.COAT_STEMS, 3: sets.CARRIER_STEMS,
               4: sets.CHAIN_STEMS, 5: sets.JOB_STEMS, 6: sets.FATE_STEMS,
               7: sets.CHROMATID_STEMS, 8: sets.POLYSACCHARIDE_STEMS, 9: sets.BEAKER_STEMS,
               10: sets.LIPID_STEMS,
               11: sets.FAMILY_STEMS, 12: sets.EAR_STEMS, 13: sets.SKIN_STEMS,
               14: sets.SPOT_STEMS, 15: sets.TUBE_STEMS, 16: sets.MILK_STEMS,
               17: sets.CUTTER_STEMS, 18: sets.JAR_STEMS, 19: sets.MEETING_STEMS,
               20: sets.VESSEL_STEMS,
               21: sets.TRACE_STEMS, 22: sets.OVARY_STEMS, 23: sets.SHARE_STEMS,
               24: sets.MANGO_STEMS, 25: sets.STORE_STEMS, 26: sets.MIMOSA_STEMS,
               27: sets.SIGNAL_STEMS, 28: sets.SPRAY_STEMS, 29: sets.HEIGHT_STEMS,
               30: sets.CUT_STEMS,
               31: sets.CHAIN_ROUTE_STEMS, 32: sets.AXON_STEMS, 33: sets.GAP_STEMS,
               34: sets.CORD_STEMS, 35: sets.SENSE_STEMS, 36: sets.DARK_STEMS,
               37: sets.EAR_PART_STEMS, 38: sets.GENOME_STEMS, 39: sets.FLASK_STEMS,
               40: sets.MUSHROOM_STEMS,
               41: sets.CYCLE_STEMS, 42: sets.PARTICLE_STEMS, 43: sets.DUCT_STEMS,
               44: sets.BLOOD_STEMS, 45: sets.YOUNG_STEMS, 46: sets.SKIN_KIND_STEMS,
               47: sets.SALT_STEMS, 48: sets.WHEEL_STEMS, 49: sets.COPIER_STEMS,
               50: sets.HEAT_STEMS,
               51: sets.ENTRY_STEMS, 52: sets.SLICE_STEMS, 53: sets.CELERY_STEMS,
               54: sets.ADDRESS_STEMS, 55: sets.FLOW_STEMS, 56: sets.SUGAR_STEMS,
               57: sets.CLOCK_STEMS, 58: sets.ARM_STEMS, 59: sets.DYE_STEMS,
               60: sets.CLIMB_STEMS,
               61: sets.POT_STEMS, 62: sets.PORE_DAY_STEMS, 63: sets.JUICE_STEMS,
               64: sets.SWIMMER_STEMS, 65: sets.PAINT_STEMS, 66: sets.LIFETIME_STEMS,
               67: sets.MEN_STEMS, 68: sets.STRIP_STEMS, 69: sets.EARLY_STEMS,
               70: sets.WAITING_STEMS,
               71: sets.ROD_STEMS, 72: sets.TREE_STEMS, 73: sets.LAKE_STEMS,
               74: sets.GROWTH_STEMS, 75: sets.ALIVE_STEMS, 76: sets.ROCK_STEMS,
               77: sets.TRAP_STEMS, 78: sets.SALMON_STEMS, 79: sets.YIELD_STEMS,
               80: sets.BENCH_STEMS,
               81: sets.BAG_STEMS, 82: sets.SKULL_STEMS, 83: sets.SQUARE_STEMS,
               84: sets.TRAY_STEMS, 85: sets.MARKED_STEMS, 86: sets.GRAIN_STEMS,
               87: sets.CHILD_STEMS, 88: sets.SLOT_STEMS, 89: sets.SPIKE_STEMS,
               90: sets.HYBRID_STEMS,
               91: sets.YOUNG_DNA_STEMS, 92: sets.SET_STEMS, 93: sets.SENDER_STEMS,
               94: sets.WAITING_SPOT_STEMS, 95: sets.GULLET_STEMS, 96: sets.EVENING_STEMS,
               97: sets.SUGAR_MAP_STEMS, 98: sets.POSE_STEMS, 99: sets.ANSWER_STEMS,
               100: sets.WORM_STEMS}


def solver(n):
    return import_module(f"otk.sheets.posn2562_biology.q{n:02d}")


def draw(n, seed):
    q = generate(f"biology.posn2562_q{n:02d}", Random(seed))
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
    assert shown(1) == "mitochondrion"  # ก
    assert shown(2) == "rough"  # ค
    assert shown(3) == "krebs"  # ง
    assert shown(4) == "oxygen"  # ง
    assert shown(5) == "hand"  # ก
    assert shown(6) == "wine"  # ก
    assert shown(7) == "second"  # ง
    assert shown(8) == "chitin"  # ค
    assert shown(9) == "pulled"  # ข
    assert shown(10) == "sugary"  # ค
    assert solver(1).paper() == ["ก"]
    assert solver(2).paper() == ["ค"]
    assert solver(3).paper() == ["ง"]
    assert solver(4).paper() == ["ง"]
    assert solver(5).paper() == ["ก"]
    assert solver(6).paper() == ["ก"]
    assert solver(7).paper() == ["ง"]
    assert solver(8).paper() == ["ค"]
    assert solver(9).paper() == ["ข"]
    assert solver(10).paper() == ["ค"]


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


def test_the_lysosome_and_glycan_plates_draw_what_the_solvers_say():
    assert solver(1).FACTS == lysosome.ROUTE
    assert solver(2).FACTS == lysosome.COAT
    assert solver(3).FACTS == lysosome.STAGES
    assert solver(4).FACTS == lysosome.CHAIN
    assert solver(5).FACTS == lysosome.JOBS
    assert solver(6).FACTS == glycan.FATES
    assert solver(7).FACTS == glycan.CELLS
    assert solver(8).FACTS == glycan.CHAINS
    assert solver(9).FACTS == glycan.BEAKERS
    assert solver(10).FACTS == glycan.LIPIDS
    assert shown(11) == "limited"  # ง
    assert shown(12) == "three"  # ก
    assert shown(13) == "marked"  # ค
    assert shown(14) == "twice"  # ง
    assert shown(15) == "rumen"  # ง
    assert shown(16) == "brush"  # ก
    assert shown(17) == "starch"  # ข
    assert shown(18) == "pulled"  # ข
    assert shown(19) == "general"  # ข
    assert shown(20) == "speed"  # ค
    assert solver(11).paper() == ["ง"]
    assert solver(12).paper() == ["ก"]
    assert solver(13).paper() == ["ค"]
    assert solver(14).paper() == ["ง"]
    assert solver(15).paper() == ["ง"]
    assert solver(16).paper() == ["ก"]
    assert solver(17).paper() == ["ข"]
    assert solver(18).paper() == ["ข"]
    assert solver(19).paper() == ["ข"]
    assert solver(20).paper() == ["ค"]


def test_the_patchwork_and_villus_plates_draw_what_the_solvers_say():
    assert solver(11).FACTS == patchwork.FAMILIES
    assert solver(12).FACTS == patchwork.RABBITS
    assert solver(13).FACTS == patchwork.CHILDREN
    assert solver(14).FACTS == patchwork.GAMETES
    assert solver(15).FACTS == villus.TUBES
    assert solver(16).FACTS == villus.VILLUS
    assert solver(17).FACTS == villus.CUTTERS
    assert solver(18).FACTS == villus.JARS
    assert solver(19).FACTS == villus.MEETINGS
    assert solver(20).FACTS == villus.CURVES
    assert shown(21) == "lost"  # ข
    assert shown(22) == "below"  # ค
    assert shown(23) == "apart"  # ข
    assert shown(24) == "coat"  # ข
    assert shown(25) == "pine"  # ง
    assert shown(26) == "joint"  # ค
    assert shown(27) == "pull"  # ข
    assert shown(28) == "leaf"  # ค
    assert shown(29) == "raised"  # ค
    assert shown(30) == "below"  # ข
    assert solver(21).paper() == ["ข"]
    assert solver(22).paper() == ["ค"]
    assert solver(23).paper() == ["ข"]
    assert solver(24).paper() == ["ข"]
    assert solver(25).paper() == ["ง"]
    assert solver(26).paper() == ["ค"]
    assert solver(27).paper() == ["ข"]
    assert solver(28).paper() == ["ค"]
    assert solver(29).paper() == ["ค"]
    assert solver(30).paper() == ["ข"]


def test_the_orchard_and_quiver_plates_draw_what_the_solvers_say():
    assert solver(21).FACTS == quiver.TRACES
    assert solver(22).FACTS == orchard.OVARIES
    assert solver(23).FACTS == orchard.SHARES
    assert solver(24).FACTS == orchard.MANGO
    assert solver(25).FACTS == orchard.STORES
    assert solver(26).FACTS == quiver.MIMOSA
    assert solver(27).FACTS == quiver.SIGNALS
    assert solver(28).FACTS == quiver.SPRAYS
    assert solver(29).FACTS == quiver.HEIGHTS
    assert solver(30).FACTS == quiver.CUTS
    assert shown(31) == "fight"  # ก
    assert shown(32) == "thick_wrapped"  # ค
    assert shown(33) == "cut"  # ข
    assert shown(34) == "back"  # ก, ค
    assert shown(35) == "taste"  # ง
    assert shown(36) == "no_rods"  # ข
    assert shown(37) == "ampulla"  # ก
    assert shown(38) == "archaeon"  # ข
    assert shown(39) == "virus"  # ก
    assert shown(40) == "gill"  # ค
    assert solver(31).paper() == ["ก"]
    assert solver(32).paper() == ["ค"]
    assert solver(33).paper() == ["ข"]
    assert solver(34).paper() == ["ก", "ค"]
    assert solver(35).paper() == ["ง"]
    assert solver(36).paper() == ["ข"]
    assert solver(37).paper() == ["ก"]
    assert solver(38).paper() == ["ข"]
    assert solver(39).paper() == ["ก"]
    assert solver(40).paper() == ["ค"]


def test_the_axon_and_spawn_plates_draw_what_the_solvers_say():
    assert solver(31).FACTS == axon.CHAINS
    assert solver(32).FACTS == axon.AXONS
    assert solver(33).FACTS == axon.GAPS
    assert solver(34).FACTS == axon.CORD_CUTS
    assert solver(35).FACTS == axon.SENSES
    assert solver(36).FACTS == axon.DARK
    assert solver(37).FACTS == spawn.EAR
    assert solver(38).FACTS == spawn.GENOMES
    assert solver(39).FACTS == spawn.FLASKS
    assert solver(40).FACTS == spawn.MUSHROOM
    assert shown(41) == "meiosis"  # ข
    assert shown(42) == "minus"  # ง
    assert shown(43) == "thirsty"  # ก
    assert shown(44) == "slow_breath"  # ข
    assert shown(45) == "trochophore"  # ค
    assert shown(46) == "lizard"  # ค, ง
    assert shown(47) == "adrenal"  # ค
    assert shown(48) == "start"  # ก
    assert shown(49) == "rna_maker"  # ค
    assert shown(50) == "spring"  # ข
    assert solver(41).paper() == ["ข"]
    assert solver(42).paper() == ["ง"]
    assert solver(43).paper() == ["ก"]
    assert solver(44).paper() == ["ข"]
    assert solver(45).paper() == ["ค"]
    assert solver(46).paper() == ["ค", "ง"]
    assert solver(47).paper() == ["ค"]
    assert solver(48).paper() == ["ก"]
    assert solver(49).paper() == ["ค"]
    assert solver(50).paper() == ["ข"]


def test_the_renal_and_codex_plates_draw_what_the_solvers_say():
    assert solver(41).FACTS == codex.CYCLE
    assert solver(42).FACTS == renal.PARTICLES
    assert solver(43).FACTS == renal.DUCTS
    assert solver(44).FACTS == renal.BLOODS
    assert solver(45).FACTS == codex.YOUNG
    assert solver(46).FACTS == codex.SKINS
    assert solver(47).FACTS == renal.CHAIN_ORGANS
    assert solver(48).FACTS == codex.CODONS
    assert solver(49).FACTS == codex.COPIERS
    assert solver(50).FACTS == codex.HEATS
    assert shown(51) == "naked"  # ข
    assert shown(52) == "two"  # ก
    assert shown(53) == "skin"  # ก
    assert shown(54) == "stack"  # ก
    assert shown(55) == "ring"  # ข
    assert shown(56) == "pgal"  # ข
    assert shown(57) == "cam"  # ง
    assert shown(58) == "four"  # ค
    assert shown(59) == "split"  # ง
    assert shown(60) == "leaves"  # ข
    assert solver(51).paper() == ["ข"]
    assert solver(52).paper() == ["ก"]
    assert solver(53).paper() == ["ก"]
    assert solver(54).paper() == ["ก"]
    assert solver(55).paper() == ["ข"]
    assert solver(56).paper() == ["ข"]
    assert solver(57).paper() == ["ง"]
    assert solver(58).paper() == ["ค"]
    assert solver(59).paper() == ["ง"]
    assert solver(60).paper() == ["ข"]


def test_the_shuttle_and_lamella_plates_draw_what_the_solvers_say():
    assert solver(51).FACTS == shuttle.ENTRIES
    assert solver(52).FACTS == shuttle.SLICES
    assert solver(53).FACTS == shuttle.CELERY
    assert solver(54).FACTS == lamella.ADDRESS
    assert solver(55).FACTS == lamella.FLOWS
    assert solver(56).FACTS == lamella.LEAF_SUGARS
    assert solver(57).FACTS == lamella.CLOCKS
    assert solver(58).FACTS == shuttle.ARMS
    assert solver(59).FACTS == lamella.FLOWERS
    assert solver(60).FACTS == lamella.CLIMBS
    assert shown(61) == "weeping"  # ข
    assert shown(62) == "turned"  # ก
    assert shown(63) == "phloem"  # ข
    assert shown(64) == "capless"  # ง
    assert shown(65) == "inner"  # ก
    assert shown(66) == "girl_birth"  # ค
    assert shown(67) == "taking"  # ข
    assert shown(68) == "grow"  # ข
    assert shown(69) == "blastula"  # ค
    assert shown(70) == "second"  # ก
    assert solver(61).paper() == ["ข"]
    assert solver(62).paper() == ["ก"]
    assert solver(63).paper() == ["ข"]
    assert solver(64).paper() == ["ง"]
    assert solver(65).paper() == ["ก"]
    assert solver(66).paper() == ["ค"]
    assert solver(67).paper() == ["ข"]
    assert solver(68).paper() == ["ข"]
    assert solver(69).paper() == ["ค"]
    assert solver(70).paper() == ["ก"]


def test_the_guttation_and_nursery_plates_draw_what_the_solvers_say():
    assert solver(61).FACTS == guttation.POTS
    assert solver(62).FACTS == guttation.PORE_DAYS
    assert solver(63).FACTS == guttation.JUICES
    assert solver(64).FACTS == nursery.SWIMMERS
    assert solver(65).FACTS == nursery.DYES
    assert solver(66).FACTS == nursery.LIFETIMES
    assert solver(67).FACTS == nursery.MEN
    assert solver(68).FACTS == nursery.SIGNALS
    assert solver(69).FACTS == nursery.EARLY
    assert solver(70).FACTS == nursery.EGGS
    assert shown(71) == "human"  # ข
    assert shown(72) == "spruce"  # ก
    assert shown(73) == "open"  # ค
    assert shown(74) == "doubling"  # ข
    assert shown(75) == "cared"  # ง
    assert shown(76) == "crust"  # ค
    assert shown(77) == "pitcher"  # ค
    assert shown(78) == "hatch"  # ข
    assert shown(79) == "ocean"  # ก
    assert shown(80) == "cut"  # ค
    assert solver(71).paper() == ["ข"]
    assert solver(72).paper() == ["ก"]
    assert solver(73).paper() == ["ค"]
    assert solver(74).paper() == ["ข"]
    assert solver(75).paper() == ["ง"]
    assert solver(76).paper() == ["ค"]
    assert solver(77).paper() == ["ค"]
    assert solver(78).paper() == ["ข"]
    assert solver(79).paper() == ["ก"]
    assert solver(80).paper() == ["ค"]


def test_the_taiga_and_trapline_plates_draw_what_the_solvers_say():
    assert solver(71).FACTS == trapline.RODS
    assert solver(72).FACTS == taiga.TREES
    assert solver(73).FACTS == taiga.LAKE
    assert solver(74).FACTS == taiga.GROWTH
    assert solver(75).FACTS == taiga.ALIVE
    assert solver(76).FACTS == taiga.STAGES
    assert solver(77).FACTS == trapline.TRAPS
    assert solver(78).FACTS == trapline.JOURNEY
    assert solver(79).FACTS == taiga.YIELDS
    assert solver(80).FACTS == trapline.BENCH
    assert shown(81) == "mixed"  # ข
    assert shown(82) == "lucy"  # ข
    assert shown(83) == "three"  # ค
    assert shown(84) == "selfed"  # ง
    assert shown(85) == "new_pure"  # ก
    assert shown(86) == "free"  # ข
    assert shown(87) == "blend"  # ก
    assert shown(88) == "unlike"  # ก
    assert shown(89) == "meet"  # ค
    assert shown(90) == "breakdown"  # ค
    assert solver(81).paper() == ["ข"]
    assert solver(82).paper() == ["ข"]
    assert solver(83).paper() == ["ค"]
    assert solver(84).paper() == ["ง"]
    assert solver(85).paper() == ["ก"]
    assert solver(86).paper() == ["ข"]
    assert solver(87).paper() == ["ก"]
    assert solver(88).paper() == ["ก"]
    assert solver(89).paper() == ["ค"]
    assert solver(90).paper() == ["ค"]


def test_the_punnett_and_hybrid_plates_draw_what_the_solvers_say():
    assert solver(81).FACTS == punnett.BAGS
    assert solver(82).FACTS == hybrid.SKULLS
    assert solver(83).FACTS == punnett.SQUARES
    assert solver(84).FACTS == punnett.TRAYS
    assert solver(85).FACTS == punnett.MARKED
    assert solver(86).FACTS == punnett.GRAINS
    assert solver(87).FACTS == hybrid.CHILDREN
    assert solver(88).FACTS == hybrid.SLOTS
    assert solver(89).FACTS == hybrid.SPIKES
    assert solver(90).FACTS == hybrid.FATES
    assert shown(91) == "slip"  # ง
    assert shown(92) == "same"  # ง
    assert shown(93) == "front"  # ค
    assert shown(94) == "surface"  # ง
    assert shown(95) == "behind"  # ก
    assert shown(96) == "usual"  # ข
    assert shown(97) == "muscle"  # ค
    assert shown(98) == "reach"  # ค
    assert shown(99) == "tail"  # ข
    assert shown(100) == "thin"  # ง
    assert solver(91).paper() == ["ง"]
    assert solver(92).paper() == ["ง"]
    assert solver(93).paper() == ["ค"]
    assert solver(94).paper() == ["ง"]
    assert solver(95).paper() == ["ก"]
    assert solver(96).paper() == ["ข"]
    assert solver(97).paper() == ["ค"]
    assert solver(98).paper() == ["ค"]
    assert solver(99).paper() == ["ข"]
    assert solver(100).paper() == ["ง"]


def test_the_crawler_and_messenger_plates_draw_what_the_solvers_say():
    assert solver(91).FACTS == crawler.YOUNG
    assert solver(91).PARENT == crawler.PARENT
    assert solver(92).FACTS == crawler.SETS
    assert solver(93).FACTS == messenger.SENDERS
    assert solver(94).FACTS == messenger.WAITING
    assert solver(95).FACTS == crawler.GULLET
    assert solver(96).FACTS == messenger.EVENINGS
    assert solver(97).FACTS == messenger.SUGAR_MAP
    assert solver(98).FACTS == crawler.POSES
    assert solver(99).FACTS == messenger.ANSWERS
    assert solver(100).FACTS == crawler.WORM
