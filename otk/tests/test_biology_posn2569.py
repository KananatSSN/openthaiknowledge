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
from otk.sets._support import census_diagrams as census
from otk.sets._support import habitat_diagrams as habitat
from otk.sets._support import lineage_diagrams as lineage
from otk.sets._support import thallus_diagrams as thallus
from otk.sets._support import brood_diagrams as brood
from otk.sets._support import endocrine_diagrams as endocrine
from otk.sets._support import action_diagrams as action
from otk.sets._support import sense_diagrams as sense
from otk.sets._support import circuit_diagrams as circuit
from otk.sets._support import defence_diagrams as defence
from otk.sets._support import kidney_diagrams as kidney
from otk.sets._support import breath_diagrams as breath
from otk.sets._support import digestion_diagrams as digestion
from otk.sets._support import chloroplast_diagrams as chloroplast
from otk.sets._support import growth_diagrams as growth
from otk.sets._support import botany_diagrams as botany
from otk.sets._support import chromosome_diagrams as chromosomes
from otk.sets._support import cloning_diagrams as cloning
from otk.sets._support import cross_diagrams as crosses
from otk.sets._support import division_diagrams as division
from otk.sets._support import microscope_diagrams as scopes
from otk.sets._support import molecule_diagrams as molecules
from otk.sets._support import pathway_diagrams as pathways
from otk.sets._support import population_diagrams as populations
from otk.sets._support import wood_diagrams as wood
from otk.sets.biology.olympiad import posn2569 as sets

NUMBERS = tuple(range(1, 121))
FAMILIES = (molecules.STORE_PANELS, molecules.TAIL_PANELS, molecules.RNASE_PANELS, molecules.GLUCAN_PANELS,
            molecules.CHANGE_PANELS, scopes.VIEW_PANELS, scopes.MICROMETERS, scopes.SCOPE_PANELS,
            scopes.SKELETON_PANELS, scopes.EGG_PANELS,
            pathways.ROUTE_PLATES, pathways.CROSSING_PLATES, pathways.KREBS_PLATES, pathways.TRACER_PLATES,
            pathways.FERMENT_PLATES, division.BLOCK_PANELS, division.MASS_GRAPHS, division.STAGE_PANELS,
            division.EXCHANGE_PANELS, division.GAMETE_PANELS,
            chromosomes.MEIOSIS_PANELS, chromosomes.PLACE_PANELS, chromosomes.ANAPHASE_PANELS,
            chromosomes.GENE_PLATES, chromosomes.DNA_PLATES, chromosomes.FORK_PANELS,
            crosses.FRUIT_PANELS, crosses.GRID_PANELS, crosses.RATIO_PANELS, crosses.FLY_PANELS,
            cloning.PCR_CARDS, cloning.GEL_PLATES, cloning.PLASMID_PLATES, cloning.MAP_PANELS,
            populations.COUPLE_PANELS, populations.PET_PANELS, populations.LIMB_PANELS, populations.FLOCKS,
            populations.BARRIER_PANELS, populations.GENOTYPE_PANELS,
            botany.SAC_PANELS, botany.ORIGIN_PANELS, botany.POLLEN_PLATES, botany.MERISTEM_PLATES,
            botany.SIDE_ROOT_PLATES, wood.SECONDARY_PLATES, wood.LEAF_CELL_PLATES, wood.STEM_PANELS,
            wood.RING_PLATES, wood.CELL_PANELS,
            chloroplast.NADPH_GRAPHS, chloroplast.LEAF_PLATES, chloroplast.MEMBRANE_PLATES,
            chloroplast.MUTANT_PANELS, chloroplast.CALVIN_PLATES, growth.ROOT_PATH_PLATES,
            growth.FLOW_MODEL_PLATES, growth.CULTURE_PANELS, growth.HORMONE_TEST_PANELS,
            growth.DROUGHT_GRAPHS,
            breath.GILL_PANELS, breath.PH_GRAPHS, breath.BREATHING_PANELS,
            breath.BIRD_PLATES, breath.SYSTEM_PANELS, digestion.GUT_PANELS,
            digestion.INTESTINE_PLATES, digestion.GASTRIN_PANELS, digestion.JUICE_PANELS,
            digestion.PROTEASE_PLATES,
            circuit.FLOW_PANELS, circuit.VOLUME_PANELS, circuit.CIRCUIT_PANELS,
            circuit.LYMPH_PLATES, defence.SKIN_PLATES, defence.IMMUNE_PANELS,
            defence.ANTIBODY_GRAPHS, kidney.HANDLING_PANELS, kidney.DUCT_PLATES,
            kidney.FLUID_PANELS,
            action.SWIMMER_PANELS, action.GUT_MOVE_PANELS, action.BRIDGE_PANELS,
            action.THYROID_PLATES, action.AXIS_PANELS, sense.INSECT_PLATES,
            sense.RETINA_PLATES, sense.TREE_PLATES, sense.REFLEX_PLATES,
            sense.HEARING_PLATES,
            brood.FERTILISING_PANELS, brood.CUCKOO_PANELS, brood.GASTRULA_PANELS,
            brood.FLY_CELL_PANELS, brood.CLAM_CHARTS, endocrine.RECEPTOR_PANELS,
            endocrine.CALCIUM_PLATES, endocrine.EGG_LINE_PANELS, endocrine.CYCLE_GRAPHS,
            endocrine.TESTIS_PANELS,
            lineage.CYCAD_PLATES, lineage.SEED_PANELS, lineage.VERTEBRATE_PANELS,
            lineage.BIRTH_PANELS, lineage.BODY_PANELS, thallus.PARTNER_PANELS,
            thallus.PROTIST_LIGHT_PANELS, thallus.ROT_PANELS, thallus.ALGA_PANELS,
            thallus.LIVERWORT_PLATES,
            census.FRAME_PANELS, census.SURVIVAL_GRAPHS, census.YEAST_GRAPHS,
            census.ORCHARD_GRAPHS, census.PARTNERSHIP_PANELS, habitat.SPACING_PANELS,
            habitat.WETLAND_PLATES, habitat.FIRE_PANELS, habitat.FOREST_PANELS,
            habitat.BIOME_PANELS)
#: Families that are not four parts in eight balanced orders.
UNBALANCED = (scopes.MICROMETERS, division.MASS_GRAPHS, cloning.PCR_CARDS, populations.FLOCKS)
SPECS = {spec.asset_id: spec for family in FAMILIES for spec in family}
#: Questions whose choices are the four panels (or numbers) of a plate, and the stems their cases use.
PANEL_STEMS = {1: sets.STORE_STEMS, 2: sets.TAIL_STEMS, 3: sets.RNASE_STEMS, 4: sets.GLUCAN_STEMS,
               5: sets.CHANGE_STEMS, 6: sets.VIEW_STEMS, 8: sets.SCOPE_STEMS, 9: sets.SKELETON_STEMS,
               10: sets.EGG_STEMS, 11: sets.ROUTE_STEMS, 12: sets.CROSSING_STEMS, 13: sets.BLOCK_STEMS,
               15: sets.KREBS_STEMS, 16: sets.TRACER_STEMS, 17: sets.FERMENT_STEMS, 18: sets.STAGE_STEMS,
               19: sets.EXCHANGE_STEMS, 20: sets.GAMETE_STEMS, 21: sets.FAULT_STEMS, 22: sets.LINK_STEMS,
               23: sets.ANAPHASE_STEMS, 24: sets.GENE_STEMS, 26: sets.STALL_STEMS, 27: sets.FRUIT_STEMS,
               28: sets.GRID_STEMS, 29: sets.RATIO_STEMS, 30: sets.FLY_STEMS, 31: sets.COUPLE_STEMS,
               33: sets.GEL_STEMS, 34: sets.PLASMID_STEMS, 35: sets.PET_STEMS, 36: sets.MAP_STEMS,
               37: sets.LIMB_STEMS, 39: sets.BARRIER_STEMS, 40: sets.GENOTYPE_STEMS, 41: sets.SAC_STAGE_STEMS,
               42: sets.ORIGIN_STEMS, 43: sets.POLLEN_STEMS, 44: sets.MERISTEM_STEMS,
               45: sets.SIDE_ROOT_STEMS, 46: sets.SECONDARY_STEMS, 47: sets.LEAF_CELL_STEMS,
               48: sets.STEM_STEMS, 49: sets.RING_STEMS, 50: sets.CONDUCTING_STEMS,
               51: sets.ROOT_PATH_STEMS, 52: sets.FLOW_MODEL_STEMS, 53: sets.NADPH_STEMS,
               54: sets.LEAF_PLATE_STEMS, 55: sets.MEMBRANE_STEMS, 56: sets.MUTANT_STEMS,
               57: sets.CALVIN_STEMS, 58: sets.CULTURE_STEMS, 59: sets.HORMONE_TEST_STEMS,
               60: sets.DROUGHT_STEMS,
               61: sets.GUT_STEMS, 62: sets.INTESTINE_STEMS, 63: sets.GASTRIN_STEMS,
               64: sets.JUICE_STEMS, 65: sets.PROTEASE_STEMS, 66: sets.GILL_STEMS,
               67: sets.PH_STEMS, 68: sets.BREATHING_STEMS, 69: sets.BIRD_STEMS,
               70: sets.SYSTEM_STEMS,
               71: sets.FLOW_STEMS, 72: sets.VOLUME_STEMS, 73: sets.CIRCUIT_STEMS,
               74: sets.LYMPH_STEMS, 75: sets.SKIN_STEMS, 76: sets.IMMUNE_STEMS,
               77: sets.ANTIBODY_STEMS, 78: sets.HANDLING_STEMS, 79: sets.DUCT_STEMS,
               80: sets.FLUID_STEMS,
               81: sets.INSECT_STEMS, 82: sets.RETINA_STEMS, 83: sets.TREE_STEMS,
               84: sets.REFLEX_STEMS, 85: sets.HEARING_STEMS, 86: sets.SWIMMER_STEMS,
               87: sets.GUT_MOVE_STEMS, 88: sets.BRIDGE_STEMS, 89: sets.THYROID_STEMS,
               90: sets.AXIS_STEMS,
               91: sets.RECEPTOR_STEMS, 92: sets.CALCIUM_STEMS, 93: sets.EGG_LINE_STEMS,
               94: sets.CYCLE_STEMS, 95: sets.FERTILISING_STEMS, 96: sets.CUCKOO_STEMS,
               97: sets.GASTRULA_STEMS, 98: sets.TESTIS_STEMS, 99: sets.FLY_CELL_STEMS,
               100: sets.CLAM_STEMS,
               101: sets.PARTNER_STEMS, 102: sets.PROTIST_LIGHT_STEMS, 103: sets.ROT_STEMS,
               104: sets.ALGA_STEMS, 105: sets.LIVERWORT_STEMS, 106: sets.CYCAD_STEMS,
               107: sets.SEED_STEMS, 108: sets.VERTEBRATE_STEMS, 109: sets.BIRTH_STEMS,
               110: sets.BODY_STEMS,
               111: sets.FRAME_STEMS, 112: sets.SPACING_STEMS, 113: sets.SURVIVAL_STEMS,
               114: sets.YEAST_STEMS, 115: sets.WETLAND_STEMS, 116: sets.ORCHARD_STEMS,
               117: sets.FIRE_STEMS, 118: sets.PARTNERSHIP_STEMS, 119: sets.FOREST_STEMS,
               120: sets.BIOME_STEMS}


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
    place = m.ANSWER - 1 if isinstance(m.ANSWER, int) else "ABCD".index(m.ANSWER)
    return m.PARAMS["parts"][place]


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
    assert shown(11) == "golgi"                        # ก
    assert shown(12) == "aquaporin"                    # ง is false: the lipid is the slow way
    assert shown(13) == "separate"                     # ก more surface for the volume
    a, b = solver(14).A, solver(14).B
    assert b[4] < 0 and a[2] > 0 and a.index(0) > b.index(0) and abs(a[5]) < abs(b[5])  # only ค holds
    assert shown(15) == "ketoglutarate"                # ข
    assert shown(16) == "water"                        # ก
    assert shown(17) == "glycolysis"                   # ก
    assert [solver(18).count(s)[0] for s in ("metaphase", "anaphase", "anaphase1", "anaphase2")] == [
        46, 92, 46, 46]                                # ข
    assert shown(19) == "non_sisters"                  # ง is false
    assert shown(20) == "egg_two_x"                    # ข is false: the mother can be the source
    assert solver(21).paper() == ["ก"]                 # 5, 5, 7, 7
    assert shown(22) == "different_pairs"              # ข
    assert shown(23) == "no_centromere"                # ค
    assert shown(24) == "promoter"                     # ข
    assert solver(25).ANSWER == 4                      # ค
    assert shown(26) == "no_ligase"                    # ง
    assert solver(27).PARAMS["case"] == "AaBB" and shown(27) == "two_shapes"  # ข
    assert solver(28).punnett("either is enough") == (15, 0, 1)  # ก
    assert [k for k in solver(29).LOOKS if solver(29).same_ratio(k)] == ["incomplete", "codominance"]  # ข
    assert shown(30) == "two_to_one"                   # ข
    assert solver(31).paper() == ({"father_bald", "both_bald"}, {1, 2})  # ก
    assert solver(32).ANSWER == 170                    # ค
    assert solver(33).paper() == "S6"                  # ง
    assert shown(34) == "in_amp" and solver(34).FACTS["in_amp"][1]  # ค
    assert shown(35) == "darwin"                       # ง
    fits = solver(36).paper()
    assert set(fits) == {"ก", "ข", "ค"} and min(fits, key=fits.get) == "ข"
    assert shown(37) == "arm_butterfly"                # ข is false
    assert solver(38).ANSWER == 980                    # ค
    assert shown(39) == "short_tube"                   # ก
    assert shown(40) == "p_04"                         # ก: p = 0.4 and 48 % Tt
    assert shown(41) == "mature"                       # ข
    assert shown(42) == "multiple"                     # ง
    assert shown(43) == "first_mitosis"                # ข
    assert solver(44).paper() == ["ง"]
    assert shown(45) == "pericycle"                    # ข
    assert shown(46) == "phelloderm"                   # ค
    assert shown(47) == "bundle_sheath"                # ก
    assert shown(48) == "scattered"                    # ง
    assert shown(49) == "late_wood"                    # ก
    assert shown(50) == "vessel_member"                # ค
    assert shown(51) == "casparian_strip"  # ก
    assert shown(52) == "source_bulb"  # ค
    assert shown(53) == "light_no_co2"  # ก
    assert shown(54) == "c3_mesophyll"  # ข
    assert shown(55) == "photosystem_1"  # ก
    assert shown(56) == "no_reductase"  # ง
    assert shown(57) == "reduction"  # ข
    assert shown(58) == "roots"  # ง
    assert shown(59) == "ethylene"  # ค
    assert shown(60) == "driest"  # ง
    assert solver(54).paper() == ["ข"]
    assert solver(60).paper() == ["ง"]
    assert shown(61) == "carnivore"  # ก
    assert shown(62) == "ileum_end"  # ค
    assert shown(63) == "no_g_cells"  # ค
    assert shown(64) == "fat_and_peptides"  # ง
    assert shown(65) == "enterokinase"  # ข
    assert shown(66) == "reversed"  # ข
    assert shown(67) == "fast_deep"  # ค
    assert shown(68) == "normal"  # ข
    assert shown(69) == "lung"  # ง
    assert shown(70) == "shrimp"  # ก
    assert solver(66).paper() == ["ข"]
    assert solver(68).paper() == ["ข"]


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
        elif n == 32:
            forward, reverse = re.findall(r"′-([ACGT]+)-", stem)
            assert answer == f"{check(spec.sequence, forward, reverse)} bp"
        elif n == 38:
            total = int(re.search(r"([\d,]+) ตัว", stem)[1].replace(",", ""))
            found = check(spec.black * total // 100, total, "WW" if "พันธุ์แท้" in stem else "Ww")
            assert answer == f"{found:,} ตัว"
        elif n == 25:
            sperm = int(re.search(r"(\d+) พิโกกรัม", stem)[1])
            stage = spec.parts[int(re.search(r"หมายเลข (\d)", stem)[1]) - 1]
            assert answer == f"{check(stage, sperm)} พิโกกรัม"
        elif n == 14:
            case, = (c for c, words in sets.MASS_STEMS.items() if stem.endswith(words))
            options = tuple(int(c.rstrip("%")) for c in choices)
            assert answer == f"{check(case, spec.a, spec.b, options)}%"
        else:
            case, = (c for c, words in PANEL_STEMS[n].items() if words == stem)
            found = check(case=case, parts=spec.parts)
            assert answer == (f"หมายเลข {found}" if isinstance(found, int) else f"ภาพ {found}")


def test_ids_are_unique_and_every_part_stands_equally_often_in_every_place():
    assert len(SPECS) == sum(map(len, FAMILIES)) == 8 * (len(FAMILIES) - 1) + len(populations.FLOCKS)
    for family in FAMILIES:
        if family in UNBALANCED:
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
    assert solver(13).BLOCKS == division.BLOCKS
    assert solver(20).GAMETES == division.GAMETES
    assert solver(21).MEIOSES == chromosomes.MEIOSES and solver(22).GENE_PLACES == chromosomes.GENE_PLACES
    assert solver(25).SPERM_STAGES == chromosomes.SPERM_STAGES
    assert solver(27).FRUITS == crosses.FRUITS and solver(28).GRIDS == crosses.GRIDS
    assert solver(29).RATIOS == crosses.RATIOS and solver(30).FLIES == crosses.FLIES
    assert solver(31).COUPLES == populations.COUPLES and solver(33).GEL_LANES == cloning.GEL_LANES
    assert solver(35).PET_STORIES == populations.PET_STORIES
    assert solver(36).RESTRICTION_MAPS == cloning.RESTRICTION_MAPS
    assert solver(40).GENOTYPES == populations.GENOTYPES
    assert solver(41).FACTS == botany.SAC_STAGES and solver(42).FACTS == botany.FRUIT_ORIGINS
    assert solver(49).RING_WIDTHS == wood.RING_WIDTHS
    for part, carbons in pathways.KREBS_ACIDS.items():
        assert solver(15).FACTS[part][0] == carbons


def test_each_tissue_loses_more_the_stronger_the_sucrose_and_balances_once():
    for graph in division.MASS_GRAPHS:
        for line in (graph.a, graph.b):
            assert list(line) == sorted(line, reverse=True) and line.count(0) == 1 and len(line) == 11


@pytest.mark.parametrize("asset_id", [family[0].asset_id for family in FAMILIES])
def test_plates_are_sharp_and_keep_a_clear_margin(asset_id, tmp_path, monkeypatch):
    monkeypatch.setenv("GENERATOR_DIAGRAM_DIR", str(tmp_path))
    picture = Image.open(diagram_path(asset_id)).convert("L")
    assert picture.width >= 1200
    for box in ((0, 0, picture.width, 4), (0, 0, 4, picture.height),
                (0, picture.height - 4, picture.width, picture.height),
                (picture.width - 4, 0, picture.width, picture.height)):
        assert picture.crop(box).getextrema()[0] > 245


def test_the_chloroplast_and_growth_plates_draw_what_the_solvers_say():
    curves = chloroplast.NADPH_CURVES
    assert max(curves, key=lambda name: curves[name][-1]) == "light_no_co2"
    for name, (atp, nadph) in chloroplast.MUTANTS.items():
        light, reductase, synthase = solver(56).FACTS[name]
        assert (atp > 0, nadph > 0) == (light and synthase, light and reductase)
    assert solver(58).FACTS == growth.CULTURES
    aba, stages = growth.ABA_DAYS, growth.DROUGHT_STAGES
    assert aba[int(stages["driest"])] == max(aba) and aba[int(stages["watered"])] == min(aba)
    # Three turns of the cycle: carbon in equals carbon out.
    steps = solver(57).FACTS.values()
    assert sum(step[0] for step in steps) == sum(step[3] for step in steps)


def test_the_digestion_and_breath_plates_draw_what_the_solvers_say():
    assert solver(61).FACTS == digestion.GUTS and solver(63).FACTS == digestion.GASTRIN_CASES
    assert solver(64).FACTS == digestion.DUODENUM_TESTS and solver(68).FACTS == breath.BREATHING
    assert solver(70).FACTS == breath.BLOOD_SYSTEMS and breath.DEAD_SPACE == 150
    assert shown(71) == "capillary"  # ง
    assert shown(72) == "exercise"  # ง
    assert shown(73) == "bird"  # ง
    assert shown(74) == "lymph_capillary"  # ก
    assert shown(75) == "neutrophil"  # ก
    assert shown(76) == "cytotoxic_t"  # ข
    assert shown(77) == "antiserum"  # ก
    assert shown(78) == "part_taken_back"  # ก
    assert shown(79) == "channel"  # ง
    assert shown(80) == "creatinine"  # ค
    assert shown(81) == "ganglion"  # ก
    assert shown(82) == "rod"  # ก
    assert shown(83) == "crocodile"  # ค
    assert shown(84) == "relay"  # ง
    assert shown(85) == "hair_cell"  # ง
    assert shown(86) == "sperm"  # ก
    assert shown(87) == "peristalsis"  # ค
    assert shown(88) == "rigor"  # ข
    assert shown(89) == "c_cell"  # ข
    assert shown(90) == "hypothalamus"  # ก
    assert solver(85).paper() == ["ง"]
    assert solver(90).paper() == ["ก"]
    assert shown(91) == "intracellular"  # ค
    assert shown(92) == "intestine"  # ค
    assert shown(93) == "primary"  # ง
    assert shown(94) == "estrogen"  # ก
    assert shown(95) == "seahorse"  # ข
    assert shown(96) == "touch"  # ง
    assert shown(97) == "bird"  # ก
    assert shown(98) == "sertoli_damage"  # ค
    assert shown(99) == "male"  # ข
    assert shown(100) == "medium"  # ค
    assert shown(101) == "rhizobium"  # ก
    assert shown(102) == "euglena"  # ข
    assert shown(103) == "white_rot"  # ง
    assert shown(104) == "red"  # ข
    assert shown(105) == "spore"  # ก
    assert shown(106) == "embryo"  # ง
    assert shown(107) == "pod"  # ค
    assert shown(108) == "lamprey"  # ข
    assert shown(109) == "guppy"  # ค
    assert shown(110) == "false_cavity"  # ข
    assert shown(111) == "starfish"  # ก
    assert shown(112) == "penguins"  # ก
    assert shown(113) == "early_loss"  # ง
    assert shown(114) == "slow_start"  # ก
    assert shown(115) == "stork"  # ค
    assert shown(116) == "hawk"  # ง
    assert shown(117) == "burnt_soil"  # ก
    assert shown(118) == "egret_buffalo"  # ค
    assert shown(119) == "even"  # ข
    assert shown(120) == "rain_forest"  # ข
    assert solver(116).paper() == ["ง"]
    assert solver(118).paper() == ["ค"]
    assert solver(119).paper() == ["ข"]
    assert solver(120).paper() == ["ข"]
    assert solver(101).paper() == ["ก"]
    assert solver(102).paper() == ["ข"]
    assert solver(104).paper() == ["ข"]
    assert solver(107).paper() == ["ค"]
    assert solver(109).paper() == ["ค"]
    assert solver(91).paper() == ["ค"]
    assert solver(93).paper() == ["ง"]
    assert solver(99).paper() == ["ข"]
    assert solver(78).paper() == ["ก"]
    for name, ((w0, w1, b0, b1), opposite) in breath.GILLS.items():
        assert solver(66).FACTS[name] == (w0, w1, b0, b1, opposite)
        assert w0 - w1 == b1 - b0                          # equal flows: what the water loses the blood gains
    assert {volume * rate for volume, rate in breath.BREATHING.values()} == {6000}
    ends = {name: values[-1] - values[0] for name, values in breath.PH_CURVES.items()}
    assert ends["fast_deep"] > 0 > ends["too_shallow"] and ends["quiet"] == ends["fast_then_normal"] == 0


def test_the_circuit_defence_and_kidney_plates_draw_what_the_solvers_say():
    assert solver(72).FACTS == circuit.HEART_VOLUMES and solver(73).FACTS == circuit.CIRCUITS
    assert solver(78).FACTS == kidney.HANDLING and solver(80).FACTS == kidney.FLUID_LEVELS
    curves = defence.ANTIBODY_CURVES
    assert curves["antiserum"][1] > 0 == curves["one_vaccine"][1]
    assert curves["two_vaccines"][:6] == curves["one_vaccine"][:6]
    assert max(curves["two_vaccines"]) > 3 * max(curves["one_vaccine"])


def test_the_sense_and_action_plates_draw_what_the_solvers_say():
    traits = dict(sense.TREE)
    assert solver(83).FACTS == {name: traits[name] for name in sense.TREE_ANIMALS}
    # The crocodile shares more of its way with the bird than any other numbered animal does.
    shared = {name: len(set(traits[name]) & set(traits["bird"])) - len(set(traits[name]) - set(traits["bird"]))
              for name in sense.TREE_ANIMALS}
    assert max(shared, key=shared.get) == "crocodile"
    assert solver(88).FACTS == action.BRIDGES and solver(90).FACTS == action.AXIS_FAULTS


def test_the_endocrine_and_brood_plates_draw_what_the_solvers_say():
    egg = 20 / (endocrine.EGG_LINE["ovum"][0] * endocrine.EGG_LINE["ovum"][1])
    assert solver(93).FACTS == {cell: (count, strands, round(count * strands * egg)) for cell, (count, strands) in endocrine.EGG_LINE.items()}
    assert solver(98).FACTS == endocrine.TESTIS_CASES
    assert solver(99).FACTS == brood.FLY_CELLS and solver(100).FACTS == brood.CLAMS
    # A male's gametes are what is left of his cell when each pair is parted.
    others, sexes = brood.FLY_CELLS["male"]
    assert {(others // 2, sex) for sex in sexes} == {brood.FLY_CELLS["x_gamete"], brood.FLY_CELLS["y_gamete"]}


def test_the_thallus_and_lineage_plates_draw_what_the_solvers_say():
    assert solver(103).FACTS == thallus.ROTS
    for alga, pigments in thallus.ALGAE.items():
        special = solver(104).FACTS[alga][0].replace("chlorophyll", "Chl").capitalize()
        assert special in pigments
        assert sum(special in other for other in thallus.ALGAE.values()) == (2 if special == "Chl c" else 1)
    assert {animal: facts[3] for animal, facts in solver(108).FACTS.items()} == lineage.FOUR_VERTEBRATES


def test_the_census_and_habitat_plates_draw_what_the_solvers_say():
    assert solver(113).FACTS == {kind: tuple(round(census.survivors(kind, age), 1) for age in (10, 50, 90)) for kind in census.SURVIVALS}
    assert solver(114).FACTS == {name: (round(census.yeast(hour)), round(census.yeast_rate(hour), 1)) for name, hour in census.YEAST_HOURS.items()}
    # The curve is steepest near half of what the flask can hold.
    steepest = max(range(181), key=lambda k: census.yeast_rate(k / 10)) / 10
    assert abs(steepest - census.YEAST_HOURS["fastest"]) < 0.2 and abs(census.yeast(steepest) / census.YEAST_LIMIT - 0.5) < 0.02
    assert solver(115).FACTS == habitat.WETLAND and solver(116).FACTS == census.ORCHARD
    assert solver(119).FACTS == habitat.FORESTS and solver(120).FACTS == habitat.BIOMES
    index = {name: habitat.shannon(counts) for name, counts in habitat.FORESTS.items()}
    assert max(index, key=index.get) == "even"
