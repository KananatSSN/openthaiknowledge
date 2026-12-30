"""Generated diagrams (math and science), drawn the first time they are asked for.

Each family pairs a tuple of specs from the problem sets with the function
in ``otk.pictures`` that draws one. Nothing is committed: a spec's PNG is
drawn into ``otk.pictures._output.output_dir()`` on first request and served
from there afterwards (and from Cloudflare's cache in front of it).

Only ids in this registry are ever drawn, so the set of drawable pictures is
finite and known in advance — a request cannot make the server draw anything
new. To grow a family, grow its spec tuple; nothing else changes.
"""

from __future__ import annotations

import importlib
import threading
from functools import lru_cache
from pathlib import Path

from typing import NamedTuple

from otk.sets._support import math_diagrams as md
from otk.sets._support import math_diagrams_geo as geo
from otk.sets._support import math_diagrams_hi as mhi
from otk.sets.math.p5 import types_of_quadrilaterals as mf
from otk.sets.math.m3 import trigonometric_ratios as mfh
from otk.sets.math.m2.congruence import CONGRUENT_PAIRS
from otk.sets.math.m1.prime_factorisation import FACTOR_TREES
from otk.sets._support import math_measure_pictures as mm
from otk.sets._support import math_pictures as mp
from otk.sets._support import math_pictures_extra as mx
from otk.sets._support import math_pictures_hi as mph
from otk.sets._support import math_pictures_add as ma
from otk.sets._support import math_pictures_p2 as mp2
from otk.sets._support import ms1_diagrams as ms1
from otk.sets._support.circuit_symbols import P6_CIRCUIT_SPECS, SYMBOL_CARDS
from otk.sets.physics.m3.series_and_parallel_circuits import CIRCUIT_SPECS
from otk.sets._support.force_diagrams import ALL_FORCE_DIAGRAM_SPECS
from otk.sets.physics.m3.waves import WAVE_SPECS
from otk.sets._support.science_skills import EXPERIMENT_CHARTS
from otk.sets._support import life_earth_diagrams as led
from otk.sets._support import diversity_diagrams as diversity
from otk.sets._support import ecology_diagrams as ecology
from otk.sets._support import embryo_diagrams as embryos
from otk.sets._support import environment_diagrams as environment
from otk.sets._support import evolution_diagrams as evolution
from otk.sets._support import hormone_diagrams as hormone
from otk.sets._support import inheritance_diagrams as inheritance
from otk.sets._support import mendel_diagrams as mendel
from otk.sets._support import movement_diagrams as movement
from otk.sets._support import microscope_diagrams as microscope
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
from otk.sets._support import lysosome_diagrams as lysosome
from otk.sets._support import glycan_diagrams as glycan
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
from otk.sets._support import wood_diagrams as wood
from otk.sets._support import cloning_diagrams as cloning
from otk.sets._support import population_diagrams as populations
from otk.sets._support import chromosome_diagrams as chromosomes
from otk.sets._support import cross_diagrams as crosses
from otk.sets._support import pathway_diagrams as pathways
from otk.sets._support import division_diagrams as division
from otk.sets._support import molecule_diagrams as molecules
from otk.sets._support import gene_diagrams as genes
from otk.sets._support import homeostasis_diagrams as homeostasis
from otk.sets._support import nerve_diagrams as nerves
from otk.sets._support import photosynthesis_diagrams as photosynthesis
from otk.sets._support import reproduction_diagrams as reproduction
from otk.sets._support import tissue_diagrams as tissues
from otk.sets._support import transport_diagrams as transport
from otk.sets._support import physiology_diagrams as body
from otk.sets._support import plant_diagrams as plants
from otk.sets._support import process_diagrams as processes
from otk.sets._support import cell_diagrams as cells
from otk.sets._support.block_programs import BLOCK_PROGRAM_SPECS
from otk.sets._support.flowcharts import FLOWCHART_SPECS
from otk.sets._support.geography import GRID_MAP_SPECS
from otk.sets.chemistry.m2.separating_solutions import APPARATUS_SPECS, CHROMA_SPECS

from ._output import output_dir

_DRAW = "otk.pictures."


class Single(NamedTuple):
    """A one-off drawing with no parameters (the skeleton, the atmosphere profile)."""
    asset_id: str


# (specs, "module:function") — the module under otk.pictures that draws them.
FAMILIES: tuple[tuple[tuple, str], ...] = (
    (md.SHAPES_2D, "math_diagrams:make_shape_2d"),
    (md.SOLIDS, "math_diagrams:make_solid"),
    (md.NETS, "math_diagrams:make_net"),
    (md.CLOCKS, "math_diagrams:make_clock"),
    (md.PROTRACTOR_ANGLES, "math_diagrams:make_protractor"),
    (md.KIND_ANGLES, "math_diagrams:make_angle_kind"),
    (md.FRACTION_PICTURES, "math_diagrams:make_fraction"),
    (md.RECT_FIGURES + md.QUAD_FIGURES + md.TRIANGLE_FIGURES + md.L_FIGURES
     + md.RIGHT_TRIANGLE_FIGURES, "math_diagrams:make_figure"),
    (md.BAR_CHARTS, "math_diagrams:make_bar_chart"),
    (md.LINE_GRAPHS, "math_diagrams:make_line_graph"),
    (md.NUMBER_LINES, "math_diagrams:make_number_line"),
    (md.LINE_FNS, "math_diagrams:make_line_fn"),
    (md.PARABOLAS, "math_diagrams:make_parabola"),
    (mhi.VENNS, "math_diagrams:make_venn"),
    (mhi.SINE_GRAPHS, "math_diagrams:make_sine"),
    (mhi.BOX_PLOTS, "math_diagrams:make_box"),
    (mhi.SCATTERS, "math_diagrams:make_scatter"),
    (mhi.NORMALS, "math_diagrams:make_normal"),
    (geo.LINE_FIGURES, "math_diagrams:make_line_ray"),
    (geo.PARALLEL_FIND + geo.PARALLEL_NAME + geo.PARALLEL_TWO, "math_diagrams:make_parallel"),
    (geo.PARALLEL_BENDS, "math_diagrams:make_parallel_bend"),
    (geo.PARALLEL_TRIANGLES, "math_diagrams:make_parallel_triangle"),
    (geo.TRI_ANGLES + geo.TRI_SIDES, "math_diagrams:make_marked_triangle"),
    (geo.PIE_CHARTS, "math_diagrams:make_pie"),
    (geo.TRANSFORMS, "math_diagrams:make_transform"),
    (geo.CIRCLE_ANGLES, "math_diagrams:make_circle_angle"),
    (geo.SIMILAR_PAIRS, "math_diagrams:make_similar"),
    (geo.SYMMETRY_SHAPES, "math_diagrams:make_symmetry"),
    (geo.TANGENTS, "math_diagrams:make_tangent"),
    (geo.CONIC_GRAPHS, "math_diagrams:make_conic"),
    (geo.RIGHT_TRIANGLES, "math_diagrams:make_right_triangle"),
    (mp.ALL_SCENES, "counting_pictures:make_scene"),
    (mp.CROSSED, "counting_pictures:make_crossed"),
    (mp.JOINED, "counting_pictures:make_joined"),
    (mp.HIDDEN, "counting_pictures:make_hidden"),
    (mp.TWO_ROWS, "counting_pictures:make_two_rows"),
    (mp.BUNDLES, "counting_pictures:make_bundles"),
    (mp2.ARRAYS, "counting_pictures:make_array"),
    (mp2.GROUPS, "counting_pictures:make_groups"),
    (mp2.MONEY, "counting_pictures:make_money"),
    (mp2.BLOCKS, "counting_pictures:make_blocks"),
    (mp2.SHADED, "counting_pictures:make_shaded"),
    (mp2.GROWING, "counting_pictures:make_growing"),
    (mm.RULERS, "measure_pictures:make_ruler"),
    (mm.PICTOGRAPHS_P1 + mm.PICTOGRAPHS_P2, "measure_pictures:make_pictograph"),
    (mm.SCALES, "measure_pictures:make_scale"),
    (mm.JUGS, "measure_pictures:make_jug"),
    (mm.CUBES, "measure_pictures:make_cubes"),
    (mx.POLYGON_PICS, "extra_pictures:make_polygon"),
    (mx.BARS, "extra_pictures:make_bars"),
    (mx.GRIDS, "extra_pictures:make_grid"),
    (mx.SPINNERS, "extra_pictures:make_spinner"),
    (mph.AREA_MODELS, "hi_pictures:make_area_model"),
    (mph.BALANCES, "hi_pictures:make_balance"),
    (mph.FRAC_LINES, "hi_pictures:make_frac_line"),
    (mph.DOUBLE_BARS, "hi_pictures:make_double_bars"),
    (mph.DOT_PLOTS, "hi_pictures:make_dot_plot"),
    (mph.HISTOGRAMS, "hi_pictures:make_histogram"),
    (mf.QUAD_PICTURES, "format_pictures:make_quad"),
    (FACTOR_TREES, "format_pictures:make_factor_tree"),
    (CONGRUENT_PAIRS, "format_pictures:make_congruent"),
    (mfh.SPECIAL_TRIANGLES, "format_pictures:make_special_triangle"),
    (ma.QUAD_INEQS, "add_pictures:make_quad_ineq"),
    (ma.ABS_GRAPHS, "add_pictures:make_abs"),
    (ma.CIRCLE_GRIDS, "add_pictures:make_circle"),
    (ma.EXP_LOG_GRAPHS, "add_pictures:make_exp_log"),
    (ma.VECTOR_GRIDS, "add_pictures:make_vectors"),
    (ma.UNIT_POINTS, "add_pictures:make_unit"),
    (ma.COS_TRIANGLES, "add_pictures:make_cos_triangle"),
    (ma.LIMIT_GRAPHS, "add_pictures:make_limit"),
    (ma.DERIV_CURVES, "add_pictures:make_deriv"),
    (ma.AREA_REGIONS, "add_pictures:make_area"),
    # Science: otk/pictures/generate.py
    ((Single("skeleton"),), "body_pictures:make_skeleton"),
    ((Single(ms1.ATMOSPHERE_ASSET),), "generate:make_atmosphere_profile"),
    (tuple(WAVE_SPECS), "generate:make_wave"),
    (tuple(CIRCUIT_SPECS), "generate:make_circuit"),
    (tuple(SYMBOL_CARDS), "generate:make_p6_symbol_card"),
    (tuple(P6_CIRCUIT_SPECS), "generate:make_p6_circuit"),
    (ms1.HEATING_CURVES, "generate:make_heating_curve"),
    (ms1.THERMOMETERS, "generate:make_thermometer"),
    (ms1.WEATHER_CHARTS, "generate:make_weather_chart"),
    (ms1.HEAT_SCENES, "generate:make_heat_scene"),
    (EXPERIMENT_CHARTS, "generate:make_experiment_chart"),
    (tuple(CHROMA_SPECS), "generate:make_chromatogram"),
    (tuple(APPARATUS_SPECS), "generate:make_apparatus"),
    (tuple(ALL_FORCE_DIAGRAM_SPECS), "generate:make_force_diagram"),
    # Technology: วิทยาการคำนวณ block programs (Phase 7 wave T3)
    (BLOCK_PROGRAM_SPECS, "generate:make_block_program"),
    (FLOWCHART_SPECS, "generate:make_flowchart"),
    # Geography: community maps and classroom plans
    (GRID_MAP_SPECS, "generate:make_grid_map"),
    # School biology: body_pictures.py. Earth science: life_earth_pictures.py
    (led.EARTH_SECTIONS, "life_earth_pictures:make_earth_section"),
    (led.FOOD_WEBS, "body_pictures:make_food_web"),
    (led.CELL_DIAGRAMS, "body_pictures:make_cell"),
    (led.SOIL_PROFILES, "life_earth_pictures:make_soil_profile"),
    (led.WATER_CYCLES, "life_earth_pictures:make_water_cycle"),
    (led.FLOWERS, "body_pictures:make_flower"),
    (led.FOOD_CHAIN_PICTURES, "body_pictures:make_food_chain"),
    (led.ROCK_CYCLES, "life_earth_pictures:make_rock_cycle"),
    (led.PLATE_PICTURES, "life_earth_pictures:make_plate"),
    (led.HEARTS, "body_pictures:make_heart"),
    (led.DIGESTIVE_PICTURES, "body_pictures:make_digestive"),
    (led.BREATHING_PICTURES, "body_pictures:make_breathing"),
    (led.PLANT_PICTURES, "body_pictures:make_plant_organs"),
    (led.ROCK_LAYERS, "life_earth_pictures:make_rock_layers"),
    # Cell biology and genetics plates: otk/pictures/cell_pictures.py
    (cells.ANIMAL_CELLS, "cell_pictures:make_animal_cell"),
    (cells.PLANT_CELLS, "cell_pictures:make_plant_cell"),
    (cells.MEIOSIS_PANELS, "cell_pictures:make_meiosis"),
    (cells.ATP_ORGANELLES, "cell_pictures:make_atp_organelles"),
    (cells.OSMOSIS_GRAPHS, "cell_pictures:make_osmosis"),
    (cells.LINKAGE_PAIRS, "cell_pictures:make_linkage"),
    # Junctions, pathways, molecules, transport, inheritance: process_pictures.py
    (processes.CELL_JUNCTIONS, "process_pictures:make_cell_junctions"),
    (processes.RESPIRATION_MAPS, "process_pictures:make_respiration_map"),
    (processes.POLYMER_PANELS, "process_pictures:make_polymer_panels"),
    (processes.STEROID_PANELS, "process_pictures:make_steroid_panels"),
    (processes.TRANSPORT_PANELS, "process_pictures:make_transport_panels"),
    (processes.INHERITANCE_CROSSES, "process_pictures:make_inheritance_crosses"),
    (processes.POLYGENE_BARS, "process_pictures:make_polygene_bars"),
    # Stomach, blood and circulation: physiology_pictures.py
    (body.GASTRIC_GLANDS, "physiology_pictures:make_gastric_gland"),
    (body.FLOW_CURVES, "physiology_pictures:make_vessel_flow_curves"),
    (body.CO2_PLATES, "physiology_pictures:make_co2_transport"),
    (body.HEART_VALVES, "physiology_pictures:make_heart_valves"),
    (body.SPUN_BLOOD, "physiology_pictures:make_spun_blood"),
    (body.CLOTTING_PLATES, "physiology_pictures:make_clotting"),
    (body.GLUCOSE_CURVES, "physiology_pictures:make_glucose_curve"),
    (body.CIRCULATION_MAP, "physiology_pictures:make_circulation_map"),
    # Plant movement, structure and reproduction: plant_pictures.py
    (plants.MOVEMENT_PANELS, "plant_pictures:make_plant_movements"),
    (plants.HORMONE_MAPS, "plant_pictures:make_hormone_routes"),
    (plants.STOMA_CHANGES, "plant_pictures:make_stoma_change"),
    (plants.LIFE_CYCLES, "plant_pictures:make_life_cycle"),
    (plants.WOOD_SECTIONS, "plant_pictures:make_wood_section"),
    (plants.SECTION_PANELS, "plant_pictures:make_plant_sections"),
    (plants.EMBRYO_SACS, "plant_pictures:make_embryo_sac"),
    (plants.FRUIT_SECTIONS, "plant_pictures:make_fruit_section"),
    # Nerves, brain and sense organs: nerve_pictures.py
    (nerves.SPIKES, "nerve_pictures:make_action_potential"),
    (nerves.SYNAPSES, "nerve_pictures:make_synapse"),
    (nerves.NEURAL_TUBES, "nerve_pictures:make_neural_tube"),
    (nerves.NERVOUS_PANELS, "nerve_pictures:make_nervous_systems"),
    (nerves.BRAIN_SECTIONS, "nerve_pictures:make_brain_section"),
    (nerves.BRAIN_PANELS, "nerve_pictures:make_vertebrate_brains"),
    (nerves.SPIN_GRAPHS, "nerve_pictures:make_canal_spin"),
    (nerves.COCHLEAS, "nerve_pictures:make_cochlea"),
    (nerves.EYES, "nerve_pictures:make_eye_focus"),
    (nerves.EARS, "nerve_pictures:make_ear_section"),
    # Fossils, microbes, fungi, plant and animal groups: diversity_pictures.py
    (diversity.ROCK_LAYERS, "diversity_pictures:make_rock_periods"),
    (diversity.CELL_PANELS, "diversity_pictures:make_four_cells"),
    (diversity.PROTIST_PANELS, "diversity_pictures:make_protist_reproduction"),
    (diversity.FUNGUS_PANELS, "diversity_pictures:make_fungal_spores"),
    (diversity.SPORE_PLANT_PANELS, "diversity_pictures:make_spore_plants"),
    (diversity.ARTHROPOD_PANELS, "diversity_pictures:make_arthropod_groups"),
    (diversity.ANIMAL_TREES, "diversity_pictures:make_animal_tree"),
    (diversity.TRAIT_TREES, "diversity_pictures:make_vertebrate_tree"),
    # Kidney, acid-base balance and the cold: homeostasis_pictures.py
    (homeostasis.URINE_PLATES, "homeostasis_pictures:make_urine_steps"),
    (homeostasis.NEPHRONS, "homeostasis_pictures:make_nephron"),
    (homeostasis.BUFFER_MAPS, "homeostasis_pictures:make_buffer_map"),
    (homeostasis.COLD_MAPS, "homeostasis_pictures:make_cold_response"),
    (homeostasis.BLOOD_GRAPHS, "homeostasis_pictures:make_blood_acid_base"),
    # DNA, replication, transcription, translation and cloning: gene_pictures.py
    (genes.DNA_LADDERS, "gene_pictures:make_dna_ladder"),
    (genes.FORKS, "gene_pictures:make_replication_fork"),
    (genes.TEMPLATES, "gene_pictures:make_transcription"),
    (genes.TRANSLATION_PANELS, "gene_pictures:make_translation_steps"),
    (genes.CLONING_PLATES, "gene_pictures:make_gene_cloning"),
    # Roots, walls, stems, organs and phloem: tissue_pictures.py
    (tissues.ROOT_PLATES, "tissue_pictures:make_root_growth"),
    (tissues.WALL_PANELS, "tissue_pictures:make_cell_walls"),
    (tissues.STEM_SECTORS, "tissue_pictures:make_stem_strength"),
    (tissues.ORGAN_PANELS, "tissue_pictures:make_organ_sections"),
    (tissues.PHLOEM_PLATES, "tissue_pictures:make_phloem_cells"),
    # Chloroplast, light, pigments, sugar and leaves: photosynthesis_pictures.py
    (photosynthesis.CHLOROPLASTS, "photosynthesis_pictures:make_chloroplast_flows"),
    (photosynthesis.LIGHT_GRAPHS, "photosynthesis_pictures:make_light_curves"),
    (photosynthesis.SPECTRUM_GRAPHS, "photosynthesis_pictures:make_pigment_spectra"),
    (photosynthesis.SUGAR_ROUTES, "photosynthesis_pictures:make_sugar_route"),
    (photosynthesis.LEAF_PAIRS, "photosynthesis_pictures:make_leaf_pair"),
    # Sap, nutrients, water loss, onion skin and potato: transport_pictures.py
    (transport.SAP_PLATES, "transport_pictures:make_sap_flow"),
    (transport.NUTRIENT_PANELS, "transport_pictures:make_nutrient_shortage"),
    (transport.WATER_LOSS_GRAPHS, "transport_pictures:make_water_loss"),
    (transport.ONION_PANELS, "transport_pictures:make_onion_cells"),
    (transport.POTATO_PANELS, "transport_pictures:make_potato_strips"),
    # Ovary, pregnancy, sperm and sex hormones: reproduction_pictures.py
    (reproduction.OVARY_PLATES, "reproduction_pictures:make_ovary"),
    (reproduction.HORMONE_GRAPHS, "reproduction_pictures:make_pregnancy_hormones"),
    (reproduction.TUBULE_PLATES, "reproduction_pictures:make_sperm_line"),
    (reproduction.GONAD_PLATES, "reproduction_pictures:make_gonad_hormones"),
    (reproduction.SPERM_CELL_PANELS, "reproduction_pictures:make_sperm_chromosomes"),
    # Blastulas, hen's egg, germ layers, placenta and stages: embryo_pictures.py
    (embryos.BLASTULA_PANELS, "embryo_pictures:make_blastula_kinds"),
    (embryos.EGG_PLATES, "embryo_pictures:make_chick_egg"),
    (embryos.LAYER_PLATES, "embryo_pictures:make_germ_layers"),
    (embryos.PLACENTA_PLATES, "embryo_pictures:make_placenta"),
    (embryos.STAGE_PANELS, "embryo_pictures:make_embryo_stages"),
    # Species pairs, populations, water cycle and pyramids: ecology_pictures.py
    (ecology.SPECIES_PANELS, "ecology_pictures:make_species_pairs"),
    (ecology.AGE_PANELS, "ecology_pictures:make_age_structure"),
    (ecology.GROWTH_GRAPHS, "ecology_pictures:make_logistic_growth"),
    (ecology.WATER_CYCLES, "ecology_pictures:make_water_cycle"),
    (ecology.PYRAMID_PANELS, "ecology_pictures:make_pyramids"),
    # Climates, ponds, haemoglobin, shivering and behaviour: environment_pictures.py
    (environment.CLIMATE_PANELS, "environment_pictures:make_climate_graphs"),
    (environment.POND_PANELS, "environment_pictures:make_pond_changes"),
    (environment.HAEMOGLOBIN_PANELS, "environment_pictures:make_haemoglobin_gases"),
    (environment.SHIVER_PLATES, "environment_pictures:make_shiver_path"),
    (environment.BEHAVIOUR_PANELS, "environment_pictures:make_animal_behaviour"),
    # Pea crosses, pollination, Punnett squares, seeds and pens: mendel_pictures.py
    (mendel.CROSS_PLATES, "mendel_pictures:make_pea_cross"),
    (mendel.POLLINATION_PANELS, "mendel_pictures:make_hand_pollination"),
    (mendel.SQUARE_PANELS, "mendel_pictures:make_punnett_squares"),
    (mendel.TRAY_PANELS, "mendel_pictures:make_seed_trays"),
    (mendel.PEN_PANELS, "mendel_pictures:make_pen_boxes"),
    # Pollen, places of genes, alleles, dominance and blood groups: inheritance_pictures.py
    (inheritance.POLLEN_PANELS, "inheritance_pictures:make_pollen_mother_cells"),
    (inheritance.GENE_PLACE_PLATES, "inheritance_pictures:make_gene_places"),
    (inheritance.ALLELE_PANELS, "inheritance_pictures:make_beetle_alleles"),
    (inheritance.DOMINANCE_PANELS, "inheritance_pictures:make_flower_dominance"),
    (inheritance.BLOOD_PANELS, "inheritance_pictures:make_blood_groups"),
    # Rock cement, chromosome changes, evidence, bills and drift: evolution_pictures.py
    (evolution.ROCK_PANELS, "evolution_pictures:make_rock_cement"),
    (evolution.CHROMOSOME_PANELS, "evolution_pictures:make_chromosome_changes"),
    (evolution.EVIDENCE_PANELS, "evolution_pictures:make_evolution_evidence"),
    (evolution.BILL_PANELS, "evolution_pictures:make_bird_bills"),
    (evolution.DRIFT_PANELS, "evolution_pictures:make_allele_drift"),
    # Signal routes, pituitary, glands, cortisol, gland removal and height: hormone_pictures.py
    (hormone.ROUTE_PANELS, "hormone_pictures:make_signal_routes"),
    (hormone.TARGET_PLATES, "hormone_pictures:make_pituitary_targets"),
    (hormone.GLAND_PLATES, "hormone_pictures:make_body_glands"),
    (hormone.CORTISOL_PANELS, "hormone_pictures:make_cortisol_levels"),
    (hormone.REMOVAL_PANELS, "hormone_pictures:make_gland_removal"),
    (hormone.HEIGHT_GRAPHS, "hormone_pictures:make_height_curves"),
    # Muscle, cilium, moving animals and scents: movement_pictures.py
    (movement.MUSCLE_PLATES, "movement_pictures:make_muscle_signal"),
    (movement.CILIUM_PLATES, "movement_pictures:make_cilium_section"),
    (movement.MOVER_PANELS, "movement_pictures:make_animal_movement"),
    (movement.SCENT_PANELS, "movement_pictures:make_scent_signals"),
    # Glucose stores, membranes, proteins and polysaccharides: molecule_pictures.py
    (molecules.STORE_PANELS, "molecule_pictures:make_glucose_stores"),
    (molecules.TAIL_PANELS, "molecule_pictures:make_membrane_tails"),
    (molecules.RNASE_PANELS, "molecule_pictures:make_rnase_states"),
    (molecules.GLUCAN_PANELS, "molecule_pictures:make_straw_polymers"),
    (molecules.CHANGE_PANELS, "molecule_pictures:make_protein_changes"),
    # Views, scales, microscope images, the cytoskeleton and egg cells: microscope_pictures.py
    (microscope.VIEW_PANELS, "microscope_pictures:make_field_views"),
    (microscope.MICROMETERS, "microscope_pictures:make_micrometer"),
    (microscope.SCOPE_PANELS, "microscope_pictures:make_microscope_images"),
    (microscope.SKELETON_PANELS, "microscope_pictures:make_cytoskeleton_jobs"),
    (microscope.EGG_PANELS, "microscope_pictures:make_egg_cell_stages"),
    # New proteins, membranes, the Krebs cycle, tracers and fermentation: pathway_pictures.py
    (pathways.ROUTE_PLATES, "pathway_pictures:make_protein_route"),
    (pathways.CROSSING_PLATES, "pathway_pictures:make_water_crossing"),
    (pathways.KREBS_PLATES, "pathway_pictures:make_krebs_acids"),
    (pathways.TRACER_PLATES, "pathway_pictures:make_tracer_ends"),
    (pathways.FERMENT_PLATES, "pathway_pictures:make_fermentation_map"),
    # Block cells, tissue mass, division, crossing over and gametes: division_pictures.py
    (division.BLOCK_PANELS, "division_pictures:make_block_cells"),
    (division.MASS_GRAPHS, "division_pictures:make_tissue_mass"),
    (division.STAGE_PANELS, "division_pictures:make_division_counts"),
    (division.EXCHANGE_PANELS, "division_pictures:make_crossing_over"),
    (division.GAMETE_PANELS, "division_pictures:make_sex_gametes"),
    # Meiosis and anaphase faults, gene places, a gene map, DNA per cell and forks: chromosome_pictures.py
    (chromosomes.MEIOSIS_PANELS, "chromosome_pictures:make_meiosis_faults"),
    (chromosomes.PLACE_PANELS, "chromosome_pictures:make_linked_genes"),
    (chromosomes.ANAPHASE_PANELS, "chromosome_pictures:make_anaphase_faults"),
    (chromosomes.GENE_PLATES, "chromosome_pictures:make_gene_map"),
    (chromosomes.DNA_PLATES, "chromosome_pictures:make_dna_amounts"),
    (chromosomes.FORK_PANELS, "chromosome_pictures:make_fork_faults"),
    # Offspring to count - fruits, flowers and flies: cross_pictures.py
    (crosses.FRUIT_PANELS, "cross_pictures:make_fruit_test_cross"),
    (crosses.GRID_PANELS, "cross_pictures:make_two_gene_flowers"),
    (crosses.RATIO_PANELS, "cross_pictures:make_flower_ratios"),
    (crosses.FLY_PANELS, "cross_pictures:make_curly_flies"),
    # PCR template, GMO gel, plasmid and restriction maps: cloning_pictures.py
    (cloning.PCR_CARDS, "cloning_pictures:make_pcr_template"),
    (cloning.GEL_PLATES, "cloning_pictures:make_gmo_gel"),
    (cloning.PLASMID_PLATES, "cloning_pictures:make_plasmid_sites"),
    (cloning.MAP_PANELS, "cloning_pictures:make_restriction_maps"),
    # Couples, plastic-eating bacteria, limbs, sheep, barriers and genotypes: population_pictures.py
    (populations.COUPLE_PANELS, "population_pictures:make_bald_couples"),
    (populations.PET_PANELS, "population_pictures:make_pet_bacteria"),
    (populations.LIMB_PANELS, "population_pictures:make_limb_pairs"),
    (populations.FLOCKS, "population_pictures:make_sheep_flock"),
    (populations.BARRIER_PANELS, "population_pictures:make_species_barriers"),
    (populations.GENOTYPE_PANELS, "population_pictures:make_genotype_bars"),
    # Embryo sac stages, flowers to fruits, pollen, meristems and a side root: botany_pictures.py
    (botany.SAC_PANELS, "botany_pictures:make_sac_stages"),
    (botany.ORIGIN_PANELS, "botany_pictures:make_fruit_origins"),
    (botany.POLLEN_PLATES, "botany_pictures:make_pollen_steps"),
    (botany.MERISTEM_PLATES, "botany_pictures:make_meristem_places"),
    (botany.SIDE_ROOT_PLATES, "botany_pictures:make_side_root"),
    # Secondary tissues, leaf cells, stems, year rings and conducting cells: wood_pictures.py
    (wood.SECONDARY_PLATES, "wood_pictures:make_secondary_tissues"),
    (wood.LEAF_CELL_PLATES, "wood_pictures:make_leaf_cells"),
    (wood.STEM_PANELS, "wood_pictures:make_stem_kinds"),
    (wood.RING_PLATES, "wood_pictures:make_year_rings"),
    (wood.CELL_PANELS, "wood_pictures:make_conducting_cells"),
    # NADPH over time, C3 and C4 leaves, the thylakoid, mutants and the Calvin cycle: chloroplast_pictures.py
    (chloroplast.NADPH_GRAPHS, "chloroplast_pictures:make_nadph_curves"),
    (chloroplast.LEAF_PLATES, "chloroplast_pictures:make_c3_and_c4_leaf"),
    (chloroplast.MEMBRANE_PLATES, "chloroplast_pictures:make_thylakoid_membrane"),
    (chloroplast.MUTANT_PANELS, "chloroplast_pictures:make_chloroplast_mutants"),
    (chloroplast.CALVIN_PLATES, "chloroplast_pictures:make_calvin_steps"),
    # Root paths, the pressure-flow model, cultures, hormone tests and drought: growth_pictures.py
    (growth.ROOT_PATH_PLATES, "growth_pictures:make_root_paths"),
    (growth.FLOW_MODEL_PLATES, "growth_pictures:make_flow_model"),
    (growth.CULTURE_PANELS, "growth_pictures:make_tissue_cultures"),
    (growth.HORMONE_TEST_PANELS, "growth_pictures:make_hormone_tests"),
    (growth.DROUGHT_GRAPHS, "growth_pictures:make_drought_aba"),
    # Oxygen along a gill, blood pH, breathing patterns, a bird's airway and blood systems: breath_pictures.py
    (breath.GILL_PANELS, "breath_pictures:make_gill_oxygen"),
    (breath.PH_GRAPHS, "breath_pictures:make_blood_ph"),
    (breath.BREATHING_PANELS, "breath_pictures:make_breathing_patterns"),
    (breath.BIRD_PLATES, "breath_pictures:make_bird_airway"),
    (breath.SYSTEM_PANELS, "breath_pictures:make_blood_systems"),
    # Animal guts, the intestine, gastrin, pancreatic juice and protein enzymes: digestion_pictures.py
    (digestion.GUT_PANELS, "digestion_pictures:make_animal_guts"),
    (digestion.INTESTINE_PLATES, "digestion_pictures:make_intestine_places"),
    (digestion.GASTRIN_PANELS, "digestion_pictures:make_gastrin_cases"),
    (digestion.JUICE_PANELS, "digestion_pictures:make_pancreatic_juice"),
    (digestion.PROTEASE_PLATES, "digestion_pictures:make_protease_cascade"),
    # Blood flow, heart volumes, vertebrate circuits and lymph: circuit_pictures.py
    (circuit.FLOW_PANELS, "circuit_pictures:make_blood_flows"),
    (circuit.VOLUME_PANELS, "circuit_pictures:make_heart_volumes"),
    (circuit.CIRCUIT_PANELS, "circuit_pictures:make_vertebrate_circuits"),
    (circuit.LYMPH_PLATES, "circuit_pictures:make_lymph_route"),
    # Inflamed skin, immune cells and antibody levels: defence_pictures.py
    (defence.SKIN_PLATES, "defence_pictures:make_inflamed_skin"),
    (defence.IMMUNE_PANELS, "defence_pictures:make_immune_cells"),
    (defence.ANTIBODY_GRAPHS, "defence_pictures:make_antibody_levels"),
    # Nephron handling, the collecting duct, and plasma, filtrate and urine: kidney_pictures.py
    (kidney.HANDLING_PANELS, "kidney_pictures:make_nephron_handling"),
    (kidney.DUCT_PLATES, "kidney_pictures:make_collecting_duct"),
    (kidney.FLUID_PANELS, "kidney_pictures:make_fluid_levels"),
    # Cells that move, gut movements, cross-bridges, thyroid tissue and a hormone axis: action_pictures.py
    (action.SWIMMER_PANELS, "action_pictures:make_cell_swimmers"),
    (action.GUT_MOVE_PANELS, "action_pictures:make_gut_movements"),
    (action.BRIDGE_PANELS, "action_pictures:make_cross_bridges"),
    (action.THYROID_PLATES, "action_pictures:make_thyroid_tissue"),
    (action.AXIS_PANELS, "action_pictures:make_hormone_axis"),
    # An insect's nerves, the retina, a vertebrate tree, a reflex and hearing cells: sense_pictures.py
    (sense.INSECT_PLATES, "sense_pictures:make_insect_nerves"),
    (sense.RETINA_PLATES, "sense_pictures:make_retina_cells"),
    (sense.TREE_PLATES, "sense_pictures:make_animal_branches"),
    (sense.REFLEX_PLATES, "sense_pictures:make_reflex_arc"),
    (sense.HEARING_PLATES, "sense_pictures:make_hearing_cells"),
    # Fertilisation, a cuckoo chick, gastrulas, fruit-fly chromosomes and a sea otter's food: brood_pictures.py
    (brood.FERTILISING_PANELS, "brood_pictures:make_fertilising_places"),
    (brood.CUCKOO_PANELS, "brood_pictures:make_cuckoo_tests"),
    (brood.GASTRULA_PANELS, "brood_pictures:make_gastrula_kinds"),
    (brood.FLY_CELL_PANELS, "brood_pictures:make_fly_cells"),
    (brood.CLAM_CHARTS, "brood_pictures:make_clam_energy"),
    # Hormone receptors, calcium balance, the egg-cell line, the monthly cycle and the testis: endocrine_pictures.py
    (endocrine.RECEPTOR_PANELS, "endocrine_pictures:make_receptor_kinds"),
    (endocrine.CALCIUM_PLATES, "endocrine_pictures:make_calcium_balance"),
    (endocrine.EGG_LINE_PANELS, "endocrine_pictures:make_egg_line"),
    (endocrine.CYCLE_GRAPHS, "endocrine_pictures:make_cycle_hormones"),
    (endocrine.TESTIS_PANELS, "endocrine_pictures:make_testis_cases"),
    # A cycad seed, seeds and fruit, four vertebrates, ways of birth and body cavities: lineage_pictures.py
    (lineage.CYCAD_PLATES, "lineage_pictures:make_cycad_seed"),
    (lineage.SEED_PANELS, "lineage_pictures:make_seed_covers"),
    (lineage.VERTEBRATE_PANELS, "lineage_pictures:make_four_vertebrates"),
    (lineage.BIRTH_PANELS, "lineage_pictures:make_birth_ways"),
    (lineage.BODY_PANELS, "lineage_pictures:make_body_cavities"),
    # Bacteria with plants, protists, rotten wood, algal pigments and a liverwort: thallus_pictures.py
    (thallus.PARTNER_PANELS, "thallus_pictures:make_nitrogen_partners"),
    (thallus.PROTIST_LIGHT_PANELS, "thallus_pictures:make_light_protists"),
    (thallus.ROT_PANELS, "thallus_pictures:make_rotting_wood"),
    (thallus.ALGA_PANELS, "thallus_pictures:make_algal_pigments"),
    (thallus.LIVERWORT_PLATES, "thallus_pictures:make_liverwort_life"),
    # Skeletons, survival curves, growing yeast, an orchard's food chain and close partners: census_pictures.py
    (census.FRAME_PANELS, "census_pictures:make_skeleton_kinds"),
    (census.SURVIVAL_GRAPHS, "census_pictures:make_survival_curves"),
    (census.YEAST_GRAPHS, "census_pictures:make_yeast_growth"),
    (census.ORCHARD_GRAPHS, "census_pictures:make_orchard_cascade"),
    (census.PARTNERSHIP_PANELS, "census_pictures:make_close_partners"),
    # Maps of spacing, a wetland's food ladder, forest fires, forest plots and biomes: habitat_pictures.py
    (habitat.SPACING_PANELS, "habitat_pictures:make_spread_maps"),
    (habitat.WETLAND_PLATES, "habitat_pictures:make_food_ladder"),
    (habitat.FIRE_PANELS, "habitat_pictures:make_forest_fires"),
    (habitat.FOREST_PANELS, "habitat_pictures:make_forest_plots"),
    (habitat.BIOME_PANELS, "habitat_pictures:make_biome_views"),
    # lipids, sugar ends, side chains, water and enzyme energy: compound_pictures.py
    (compound.LIPID_PANELS, "compound_pictures:make_lipid_kinds"),
    (compound.SUGAR_PANELS, "compound_pictures:make_sugar_ends"),
    (compound.SIDE_CHAIN_PANELS, "compound_pictures:make_side_chains"),
    (compound.WATER_PLATES, "compound_pictures:make_water_bonds"),
    (compound.ENERGY_GRAPHS, "compound_pictures:make_energy_hill"),
    # reports, wells, design steps, element shares and glucose uptake: inquiry_pictures.py
    (inquiry.REPORT_PANELS, "inquiry_pictures:make_report_graphs"),
    (inquiry.WELL_PANELS, "inquiry_pictures:make_il2_wells"),
    (inquiry.DESIGN_PANELS, "inquiry_pictures:make_design_steps"),
    (inquiry.ELEMENT_PANELS, "inquiry_pictures:make_element_shares"),
    (inquiry.UPTAKE_GRAPHS, "inquiry_pictures:make_glucose_uptake"),
    # cell plans, organelles, chromosome line-ups, plant cells and ploidy: organelle_pictures.py
    (organelle.PLAN_PANELS, "organelle_pictures:make_cell_plans"),
    (organelle.MIX_PANELS, "organelle_pictures:make_organelle_mix"),
    (organelle.LINEUP_PANELS, "organelle_pictures:make_lineups"),
    (organelle.PLANT_CELL_PANELS, "organelle_pictures:make_plant_cell_jobs"),
    (organelle.PLOIDY_PANELS, "organelle_pictures:make_ploidy_cells"),
    # vesicles, poisoned mitochondria, ATP stages, objectives and base shares: vesicle_pictures.py
    (vesicle.VESICLE_PANELS, "vesicle_pictures:make_vesicle_kinds"),
    (vesicle.MITO_PANELS, "vesicle_pictures:make_mito_poisons"),
    (vesicle.ATP_PLATES, "vesicle_pictures:make_atp_stages"),
    (vesicle.OBJECTIVE_PANELS, "vesicle_pictures:make_objective_lenses"),
    (vesicle.BASE_PANELS, "vesicle_pictures:make_base_shares"),
    # children, chromosomes 21, rabbits, a family tree and pea crosses: heredity_pictures.py
    (heredity.CHILD_PANELS, "heredity_pictures:make_child_traits"),
    (heredity.TRISOMY_PANELS, "heredity_pictures:make_trisomy_sets"),
    (heredity.RABBIT_PANELS, "heredity_pictures:make_rabbit_coats"),
    (heredity.CARRIER_TREES, "heredity_pictures:make_carrier_tree"),
    (heredity.PEA_PANELS, "heredity_pictures:make_pea_crosses"),
    # dividing plant cells, tRNA, cut DNA, DNA profiles and gene carriers: toolkit_pictures.py
    (toolkit.SQUASH_PANELS, "toolkit_pictures:make_squash_cells"),
    (toolkit.ANTICODON_PANELS, "toolkit_pictures:make_codon_partners"),
    (toolkit.CUT_PANELS, "toolkit_pictures:make_cut_ends"),
    (toolkit.PROFILE_PANELS, "toolkit_pictures:make_profile_gels"),
    (toolkit.GENE_CARRIER_PANELS, "toolkit_pictures:make_gene_carriers"),
    # proteins from bacteria, mutations, beetles, barriers between flowers and hybrids: evolve_pictures.py
    (evolve.PRODUCT_PANELS, "evolve_pictures:make_bacterial_products"),
    (evolve.CHANGED_PANELS, "evolve_pictures:make_point_changes"),
    (evolve.BEETLE_PANELS, "evolve_pictures:make_beetle_changes"),
    (evolve.POLLEN_BARRIER_PANELS, "evolve_pictures:make_pollen_barriers"),
    (evolve.HYBRID_PANELS, "evolve_pictures:make_hybrid_lines"),
    # RT-PCR, divisions and generations in a flower, a sunflower head and seeds: bloom_pictures.py
    (bloom.RT_PANELS, "bloom_pictures:make_rt_pcr_steps"),
    (bloom.DIVISION_PLATES, "bloom_pictures:make_flower_divisions"),
    (bloom.FLOWER_PLATES, "bloom_pictures:make_flower_generations"),
    (bloom.SUNFLOWER_PLATES, "bloom_pictures:make_sunflower_head"),
    (bloom.SEED_STORE_PANELS, "bloom_pictures:make_seed_stores"),
    # underground stores, a shoot tip, cell walls, potometers and seedlings: sprout_pictures.py
    (sprout.STORE_PANELS, "sprout_pictures:make_underground_stores"),
    (sprout.TIP_PLATES, "sprout_pictures:make_shoot_tip_parts"),
    (sprout.WALL_PANELS, "sprout_pictures:make_four_cell_walls"),
    (sprout.POTOMETER_PANELS, "sprout_pictures:make_potometers"),
    (sprout.SEEDLING_PANELS, "sprout_pictures:make_seedling_light"),
    # ways across a root, phloem flow, germination, day length and plant movements: sap_pictures.py
    (sap.ROUTE_PLATES, "sap_pictures:make_root_route"),
    (sap.FLOW_PLATES, "sap_pictures:make_phloem_flow"),
    (sap.DISH_PANELS, "sap_pictures:make_germination_dishes"),
    (sap.DAY_PANELS, "sap_pictures:make_day_lengths"),
    (sap.MOVEMENT_PANELS, "sap_pictures:make_stimulus_movements"),
    # stomata, leaf sections, a chloroplast at work, guts and digestive glands: fuel_pictures.py
    (fuel.SURFACE_PANELS, "fuel_pictures:make_stomata_states"),
    (fuel.LEAF_PANELS, "fuel_pictures:make_leaf_kinds"),
    (fuel.CHLOROPLAST_PLATES, "fuel_pictures:make_light_and_calvin"),
    (fuel.GUT_PANELS, "fuel_pictures:make_gut_plans"),
    (fuel.GLAND_PLATES, "fuel_pictures:make_bile_and_juice"),
    # breathing animals, swallowing, a bird's air path, air sacs and fish blood: airway_pictures.py
    (airway.BREATHER_PANELS, "airway_pictures:make_breathing_animals"),
    (airway.SWALLOW_PLATES, "airway_pictures:make_swallowing_path"),
    (airway.BIRD_PLATES, "airway_pictures:make_bird_air_path"),
    (airway.AIR_SAC_PANELS, "airway_pictures:make_air_sac_states"),
    (airway.FISH_PLATES, "airway_pictures:make_fish_blood_path"),
    # a diving seal, white blood cells, graft rejection, allergy and nerve routes: guard_pictures.py
    (guard.DIVE_PANELS, "guard_pictures:make_seal_dive"),
    (guard.WHITE_CELL_PANELS, "guard_pictures:make_white_blood_cells"),
    (guard.GRAFT_PANELS, "guard_pictures:make_graft_attack"),
    (guard.ALLERGY_PLATES, "guard_pictures:make_allergy_steps"),
    (guard.ROUTE_PANELS, "guard_pictures:make_nerve_routes"),
    # a nephron, excretory organs, water balance, an eye and receptor cells: filter_pictures.py
    (filter_plates.NEPHRON_PLATES, "filter_pictures:make_nephron_parts"),
    (filter_plates.EXCRETORY_PANELS, "filter_pictures:make_excretory_organs"),
    (filter_plates.WATER_PANELS, "filter_pictures:make_water_and_adh"),
    (filter_plates.EYE_PLATES, "filter_pictures:make_eye_parts"),
    (filter_plates.RECEPTOR_PANELS, "filter_pictures:make_receptor_cells"),
    # synapses, nerve layouts, moving single cells, moving bodies and an insect's leg: impulse_pictures.py
    (impulse.SYNAPSE_PANELS, "impulse_pictures:make_synapse_states"),
    (impulse.LAYOUT_PANELS, "impulse_pictures:make_nerve_layouts"),
    (impulse.SINGLE_CELL_PANELS, "impulse_pictures:make_protist_motion"),
    (impulse.MOVER_PANELS, "impulse_pictures:make_moving_bodies"),
    (impulse.LEG_PANELS, "impulse_pictures:make_leg_muscles"),
    # the pituitary, glands close up, insulin at work, a testis and the uterus through a month: gland_pictures.py
    (gland.PITUITARY_PLATES, "gland_pictures:make_pituitary_lobes"),
    (gland.CLOSE_UP_PANELS, "gland_pictures:make_gland_close_ups"),
    (gland.INSULIN_PANELS, "gland_pictures:make_insulin_states"),
    (gland.TESTIS_PLATES, "gland_pictures:make_testis_layers"),
    (gland.MONTH_PLATES, "gland_pictures:make_uterus_month"),
    # cleaving eggs, four ways to ask why, innate behaviour, courtship signals and learning: instinct_pictures.py
    (instinct.CLEAVAGE_PANELS, "instinct_pictures:make_cleavage_patterns"),
    (instinct.WHY_PANELS, "instinct_pictures:make_four_whys"),
    (instinct.INNATE_PANELS, "instinct_pictures:make_innate_kinds"),
    (instinct.SIGNAL_PANELS, "instinct_pictures:make_courtship_signals"),
    (instinct.CHANGE_PANELS, "instinct_pictures:make_behaviour_changes"),
    # spore bearers, ovules, sporophylls, first openings of embryos and blood pigments: kindred_pictures.py
    (kindred.BEARER_PANELS, "kindred_pictures:make_sporangia_bearers"),
    (kindred.OVULE_PANELS, "kindred_pictures:make_ovules_and_spores"),
    (kindred.SPOROPHYLL_PANELS, "kindred_pictures:make_sporophyll_parts"),
    (kindred.OPENING_PANELS, "kindred_pictures:make_blastopore_fates"),
    (kindred.BLOOD_PANELS, "kindred_pictures:make_blood_pigments"),
    # covers of prokaryotes, spores of fungi, limits on numbers, marked frogs and habitat size: tally_pictures.py
    (tally.PROKARYOTE_PANELS, "tally_pictures:make_prokaryote_covers"),
    (tally.FUNGUS_PANELS, "tally_pictures:make_fungus_spores"),
    (tally.LIMIT_PANELS, "tally_pictures:make_population_limits"),
    (tally.RECAPTURE_PANELS, "tally_pictures:make_marked_frogs"),
    (tally.HABITAT_PANELS, "tally_pictures:make_habitat_limits"),
    # life tables, reef neighbours, poison in a food chain, enriched water and lost wolves: reef_pictures.py
    (reef.AGE_TABLE_PANELS, "reef_pictures:make_age_tables"),
    (reef.NEIGHBOUR_PANELS, "reef_pictures:make_reef_neighbours"),
    (reef.CHAIN_PLATES, "reef_pictures:make_chain_poison"),
    (reef.WATER_STEP_PANELS, "reef_pictures:make_enriched_water"),
    (reef.WOLF_PLATES, "reef_pictures:make_wolves_removed"),
    # the road from glucose, Krebs acids, ATP ledgers, amino acids and long sugars: carbon_pictures.py
    (carbon.ROAD_PLATES, "carbon_pictures:make_glucose_road"),
    (carbon.ACID_PANELS, "carbon_pictures:make_acid_skeletons"),
    (carbon.LEDGER_PANELS, "carbon_pictures:make_atp_ledgers"),
    (carbon.CHANGE_PLATES, "carbon_pictures:make_amino_changes"),
    (carbon.POLYMER_PANELS, "carbon_pictures:make_wall_polymers"),
    # dividing cells, seedling organelles, chromosome sets, bonds and membrane routes: onset_pictures.py
    (onset.DIVIDING_PANELS, "onset_pictures:make_division_cells"),
    (onset.ORGANELLE_PANELS, "onset_pictures:make_seedling_organelles"),
    (onset.CHROMOSOME_PANELS, "onset_pictures:make_paired_chromosomes"),
    (onset.BOND_PANELS, "onset_pictures:make_fold_bonds"),
    (onset.ROUTE_PANELS, "onset_pictures:make_membrane_routes"),
    # shades of wheat, colour vision, gout, family trees and blood-group sugars: heirs_pictures.py
    (heirs.WHEAT_PANELS, "heirs_pictures:make_wheat_shades"),
    (heirs.SIGHT_PANELS, "heirs_pictures:make_sight_parents"),
    (heirs.GOUT_PANELS, "heirs_pictures:make_gout_crosses"),
    (heirs.FAMILY_PANELS, "heirs_pictures:make_family_trees_four"),
    (heirs.ANTIGEN_PANELS, "heirs_pictures:make_antigen_sugars"),
    # stomach walls, an insect's gut, enzyme organs, blood gases and oxygen in a lung: intake_pictures.py
    (intake.WALL_PANELS, "intake_pictures:make_stomach_walls"),
    (intake.INSECT_GUT_PLATES, "intake_pictures:make_insect_gut"),
    (intake.ORGAN_PLATES, "intake_pictures:make_enzyme_organs"),
    (intake.GAS_PANELS, "intake_pictures:make_blood_gas_dials"),
    (intake.LUNG_PLATES, "intake_pictures:make_lung_oxygen"),
    # halved flowers, a grain, fruits, plant generations and a brain: origin_pictures.py
    (origin.FLOWER_PANELS, "origin_pictures:make_flower_halves"),
    (origin.GRAIN_PLATES, "origin_pictures:make_grain_signals"),
    (origin.FRUIT_PANELS, "origin_pictures:make_edible_origins"),
    (origin.GENERATION_PANELS, "origin_pictures:make_generation_pairs"),
    (origin.BRAIN_PLATES, "origin_pictures:make_brain_hubs"),
    # vitamins crossing the gut, flytraps, cuttings, day length and hormone pairs: tropic_pictures.py
    (tropic.UPTAKE_PANELS, "tropic_pictures:make_vitamin_routes"),
    (tropic.TRAP_PANELS, "tropic_pictures:make_flytrap_states"),
    (tropic.CUTTING_PANELS, "tropic_pictures:make_cutting_roots"),
    (tropic.DAY_PANELS, "tropic_pictures:make_day_length_plants"),
    (tropic.TEAM_PANELS, "tropic_pictures:make_hormone_teams"),
    # papillae, kinds of receptor, the smallest agents, protists and fungi: microbe_pictures.py
    (microbe.PAPILLA_PANELS, "microbe_pictures:make_taste_papillae"),
    (microbe.TRIGGER_PANELS, "microbe_pictures:make_receptor_triggers"),
    (microbe.AGENT_PANELS, "microbe_pictures:make_tiny_agents"),
    (microbe.PROTIST_PANELS, "microbe_pictures:make_protist_cells"),
    (microbe.FUNGUS_PANELS, "microbe_pictures:make_fungus_forms"),
    # blocked synapses, brain chemicals, nervous systems, messengers and cone cells: relay_pictures.py
    (relay.SYNAPSE_PANELS, "relay_pictures:make_synapse_blocks"),
    (relay.SOURCE_PLATES, "relay_pictures:make_transmitter_sources"),
    (relay.PLAN_PANELS, "relay_pictures:make_nerve_plans"),
    (relay.MESSENGER_PANELS, "relay_pictures:make_messenger_routes"),
    (relay.CONE_PLATES, "relay_pictures:make_cone_spectra"),
    # vascular plants, embryos, body sections, waste organs and plasmid steps: branch_pictures.py
    (branch.VASCULAR_PANELS, "branch_pictures:make_vascular_groups"),
    (branch.OPENING_PANELS, "branch_pictures:make_first_openings"),
    (branch.SECTION_PANELS, "branch_pictures:make_body_sections"),
    (branch.WASTE_PANELS, "branch_pictures:make_waste_organs"),
    (branch.STEP_PANELS, "branch_pictures:make_plasmid_steps"),
    # reabsorption, thirst, tubule ions, a replication fork and translation: tubule_pictures.py
    (tubule.TAKEN_BACK_PANELS, "tubule_pictures:make_reabsorption_maps"),
    (tubule.THIRST_PLATES, "tubule_pictures:make_thirst_loop"),
    (tubule.ION_PANELS, "tubule_pictures:make_tubule_ions"),
    (tubule.FORK_PLATES, "tubule_pictures:make_fork_workers"),
    (tubule.MESSAGE_PLATES, "tubule_pictures:make_message_to_protein"),
    # photosynthesis at work, gas by the hour, iodine tests, carbon dioxide curves and saps: harvest_pictures.py
    (harvest.TRAFFIC_PLATES, "harvest_pictures:make_thylakoid_traffic"),
    (harvest.HOUR_PANELS, "harvest_pictures:make_gas_by_hour"),
    (harvest.IODINE_PANELS, "harvest_pictures:make_iodine_tests"),
    (harvest.POINT_PLATES, "harvest_pictures:make_co2_curves"),
    (harvest.SAP_PANELS, "harvest_pictures:make_sap_contents"),
    # changed genes, tissues of stem, leaf and bark, meristem products and conducting cells: stele_pictures.py
    (stele.MUTANT_PANELS, "stele_pictures:make_mutant_products"),
    (stele.STEM_PLATES, "stele_pictures:make_stem_tissues"),
    (stele.LEAF_AND_BARK_PLATES, "stele_pictures:make_leaf_and_bark"),
    (stele.ORIGIN_PANELS, "stele_pictures:make_meristem_products"),
    (stele.CONDUCTOR_PANELS, "stele_pictures:make_pipeline_cells"),
    # sets of chromosomes, the first week, membranes of egg and womb, and the early embryo: cradle_pictures.py
    (cradle.SET_PANELS, "cradle_pictures:make_cell_sets"),
    (cradle.WEEK_PANELS, "cradle_pictures:make_first_week"),
    (cradle.EGG_PLATES, "cradle_pictures:make_egg_membranes"),
    (cradle.WOMB_PLATES, "cradle_pictures:make_womb_membranes"),
    (cradle.EARLY_PANELS, "cradle_pictures:make_early_steps"),
    # pressure in plant tubes, stomatal pores, weather and leaves, and hormones of reproduction: vapour_pictures.py
    (vapour.PRESSURE_PANELS, "vapour_pictures:make_tube_pressures"),
    (vapour.PORE_PANELS, "vapour_pictures:make_pore_states"),
    (vapour.WEATHER_PANELS, "vapour_pictures:make_weather_leaves"),
    (vapour.CYCLE_PLATES, "vapour_pictures:make_cycle_curves"),
    (vapour.PROFILE_PANELS, "vapour_pictures:make_hormone_profiles"),
    # growing populations, energy budgets, cohorts, desert plants and rabbit burrows: meadow_pictures.py
    (meadow.GROWTH_POINT_PLATES, "meadow_pictures:make_growth_points"),
    (meadow.BUDGET_PANELS, "meadow_pictures:make_energy_budgets"),
    (meadow.COHORT_PANELS, "meadow_pictures:make_cohort_bars"),
    (meadow.DESERT_PANELS, "meadow_pictures:make_desert_answers"),
    (meadow.BURROW_PANELS, "meadow_pictures:make_burrow_quadrats"),
    # germ layers, nitrogen in the soil, climates of biomes, bird parents and Mendel's crosses: seedbed_pictures.py
    (seedbed.LAYER_PANELS, "seedbed_pictures:make_germ_origins"),
    (seedbed.NITROGEN_PLATES, "seedbed_pictures:make_nodule_and_soil"),
    (seedbed.CLIMATE_PLATES, "seedbed_pictures:make_climate_regions"),
    (seedbed.WHY_PANELS, "seedbed_pictures:make_why_birds_care"),
    (seedbed.CROSS_PANELS, "seedbed_pictures:make_pea_cross_steps"),
    # genes on fly chromosomes, fly parents, blood groups, birds of two islands and gene pools: kinship_pictures.py
    (kinship.GENE_PANELS, "kinship_pictures:make_fly_gene_pairs"),
    (kinship.PARENT_PANELS, "kinship_pictures:make_fly_parent_pairs"),
    (kinship.BLOOD_PANELS, "kinship_pictures:make_blood_group_parents"),
    (kinship.ISLAND_PANELS, "kinship_pictures:make_island_birds"),
    (kinship.POOL_PANELS, "kinship_pictures:make_gene_pool_changes"),
    # Mendel's ideas, gametes, hair and ear lobes, four-o'clock flowers and rabbit coats: progeny_pictures.py
    (progeny.IDEA_PANELS, "progeny_pictures:make_pea_allele_ideas"),
    (progeny.GAMETE_PANELS, "progeny_pictures:make_gamete_counts"),
    (progeny.LOBE_PANELS, "progeny_pictures:make_hair_and_lobes"),
    (progeny.FLOWER_CROSS_PANELS, "progeny_pictures:make_four_oclock_crosses"),
    (progeny.RABBIT_PANELS, "progeny_pictures:make_rabbit_coat_crosses"),
    # rows of DNA, counts of recessive turtles, a muscle fibre, soft bodies and joints: mover_pictures.py
    (mover.ROW_PLATES, "mover_pictures:make_dna_letter_rows"),
    (mover.RECESSIVE_PANELS, "mover_pictures:make_recessive_counts"),
    (mover.MUSCLE_PLATES, "mover_pictures:make_calcium_store"),
    (mover.SOFT_PANELS, "mover_pictures:make_soft_body_moves"),
    (mover.JOINT_PANELS, "mover_pictures:make_joint_shapes"),
    # hormones and their receptors, what sets glands off, thyroid tests, the liver and thin air: summons_pictures.py
    (summons.TARGET_PANELS, "summons_pictures:make_hormone_targets"),
    (summons.SETOFF_PANELS, "summons_pictures:make_gland_triggers"),
    (summons.TEST_PANELS, "summons_pictures:make_thyroid_blood_tests"),
    (summons.LIVER_PANELS, "summons_pictures:make_liver_signals"),
    (summons.ORGAN_PANELS, "summons_pictures:make_altitude_organs"),
    # work and molecules of the cell membrane, doors of a mitochondrion, long sugars and ways across: border_pictures.py
    (border.DUTY_PANELS, "border_pictures:make_surface_duties"),
    (border.MOLECULE_PLATES, "border_pictures:make_membrane_molecules"),
    (border.DOOR_PANELS, "border_pictures:make_mitochondrion_doors"),
    (border.SUGAR_PANELS, "border_pictures:make_sugar_chain_places"),
    (border.WAY_PANELS, "border_pictures:make_crossing_ways"),
    # yeast without air, a working muscle, fuel carbons, colchicine and big molecules: ferment_pictures.py
    (ferment.LOOP_PLATES, "ferment_pictures:make_yeast_loop"),
    (ferment.FOUND_PANELS, "ferment_pictures:make_muscle_with_air"),
    (ferment.FUEL_PANELS, "ferment_pictures:make_fuel_carbons"),
    (ferment.COLCHICINE_PANELS, "ferment_pictures:make_colchicine_cells"),
    (ferment.KIND_PANELS, "ferment_pictures:make_big_molecules"),
    # fly counts, test crosses, X chromosomes of couples and feathers of cocks and hens: pairing_pictures.py
    (pairing.TALLY_PANELS, "pairing_pictures:make_fly_tallies"),
    (pairing.TESTCROSS_PANELS, "pairing_pictures:make_testcross_bars"),
    (pairing.COUPLE_PANELS, "pairing_pictures:make_short_leg_couples"),
    (pairing.FEATHER_PANELS, "pairing_pictures:make_chicken_feathers"),
    # food tests, enzyme places, reactions, breathing, clotting and blood loss: upkeep_pictures.py
    (upkeep.FOOD_PANELS, "upkeep_pictures:make_food_test_tubes"),
    (upkeep.SPLIT_PANELS, "upkeep_pictures:make_sugar_splitters"),
    (upkeep.REACTION_PANELS, "upkeep_pictures:make_reaction_kinds"),
    (upkeep.SENSOR_PLATES, "upkeep_pictures:make_breath_sensors"),
    (upkeep.CLOT_PANELS, "upkeep_pictures:make_clot_steps"),
    (upkeep.DRIVE_PANELS, "upkeep_pictures:make_heart_and_vessel"),
    # floral diagrams, a cut trunk, an embryo sac, an ovary and nerve cords: corolla_pictures.py
    (corolla.FLOWER_PLAN_PANELS, "corolla_pictures:make_floral_diagrams"),
    (corolla.TRUNK_PLATES, "corolla_pictures:make_trunk_slice"),
    (corolla.SAC_PLATES, "corolla_pictures:make_embryo_sac_cells"),
    (corolla.FATE_PLATES, "corolla_pictures:make_ovary_fates"),
    (corolla.CORD_PANELS, "corolla_pictures:make_cord_places"),
    # kinds of immunity, broken nights, directions of growth, cytokinin and ripening: ripen_pictures.py
    (ripen.GUARD_PANELS, "ripen_pictures:make_guard_kinds"),
    (ripen.NIGHT_PANELS, "ripen_pictures:make_night_breaks"),
    (ripen.TURN_PANELS, "ripen_pictures:make_growing_toward"),
    (ripen.LEAF_PANELS, "ripen_pictures:make_cytokinin_leaves"),
    (ripen.PEAK_PANELS, "ripen_pictures:make_ripening_curves"),
    # prokaryotes, protists that look like moulds, and fungi: fringe_pictures.py
    (fringe.PROKARYOTE_PANELS, "fringe_pictures:make_microbe_portraits"),
    (fringe.MOULD_PANELS, "fringe_pictures:make_mould_lookalikes"),
    (fringe.FUNGUS_PANELS, "fringe_pictures:make_fungus_lives"),
    # nerve signals, the brain, reflexes, nerve effects, taste, the ear and the retina: wiring_pictures.py
    (wiring.SPIKE_PANELS, "wiring_pictures:make_spike_traces"),
    (wiring.BRAIN_PLATES, "wiring_pictures:make_brain_injuries"),
    (wiring.ANSWER_PANELS, "wiring_pictures:make_quick_answers"),
    (wiring.EFFECT_PANELS, "wiring_pictures:make_nerve_effects"),
    (wiring.TASTE_PLATES, "wiring_pictures:make_taste_route"),
    (wiring.EAR_PLATES, "wiring_pictures:make_ear_faults"),
    (wiring.RETINA_PANELS, "wiring_pictures:make_retina_patches"),
    # plant lines, animal groups, eggs and nitrogen waste: menagerie_pictures.py
    (menagerie.PLANT_PANELS, "menagerie_pictures:make_four_plant_lines"),
    (menagerie.GROUP_PANELS, "menagerie_pictures:make_phylum_marks"),
    (menagerie.LAYER_PANELS, "menagerie_pictures:make_who_lays_where"),
    (menagerie.WASTE_PANELS, "menagerie_pictures:make_waste_and_water"),
    # skin and heat, collecting ducts, sodium, copying DNA, codons and DNA tools: recipe_pictures.py
    (recipe.SKIN_PANELS, "recipe_pictures:make_heat_and_skin"),
    (recipe.DUCT_PANELS, "recipe_pictures:make_duct_gradients"),
    (recipe.SODIUM_PLATES, "recipe_pictures:make_sodium_shares"),
    (recipe.COPYING_PLATES, "recipe_pictures:make_copying_dna"),
    (recipe.STRAND_PLATES, "recipe_pictures:make_coding_strands"),
    (recipe.TOOL_PANELS, "recipe_pictures:make_dna_tools"),
    # PCR, crossing over, electrons, light for plants and carbon fixing: amplify_pictures.py
    (amplify.STAGE_PLATES, "amplify_pictures:make_pcr_temperatures"),
    (amplify.CELL_PANELS, "amplify_pictures:make_crossing_where"),
    (amplify.ELECTRON_PLATES, "amplify_pictures:make_electron_path"),
    (amplify.BALANCE_PANELS, "amplify_pictures:make_light_balance"),
    (amplify.COLOUR_PLATES, "amplify_pictures:make_light_spectrum"),
    (amplify.CATCH_PANELS, "amplify_pictures:make_carbon_catchers"),
    # root, stem and leaf sections, and pipes in trouble: strata_pictures.py
    (strata.ROOT_PLATES, "strata_pictures:make_root_core"),
    (strata.STEM_PLATES, "strata_pictures:make_stem_strip"),
    (strata.SLICE_PLATES, "strata_pictures:make_leaf_slice"),
    (strata.PIPE_PANELS, "strata_pictures:make_pipe_troubles"),
    # egg cells, sperm, tadpoles, helped conception, embryos and DNA counts: hatch_pictures.py
    (hatch.EGG_PANELS, "hatch_pictures:make_egg_stages"),
    (hatch.SPERM_PLATES, "hatch_pictures:make_sperm_parts"),
    (hatch.FROG_PANELS, "hatch_pictures:make_thyroxine_frogs"),
    (hatch.HELP_PANELS, "hatch_pictures:make_ways_to_conceive"),
    (hatch.EMBRYO_PANELS, "hatch_pictures:make_early_embryos"),
    (hatch.GERM_PLATES, "hatch_pictures:make_germ_layers_slice"),
    (hatch.COUNT_PANELS, "hatch_pictures:make_dna_histograms"),
    # guard cells, root walls and an aphid's meal: parch_pictures.py
    (parch.PORE_PANELS, "parch_pictures:make_guard_cell_states"),
    (parch.WALL_PLATES, "parch_pictures:make_root_water_walls"),
    (parch.APHID_PLATES, "parch_pictures:make_aphid_meal"),
    # animals that meet, ways to make food, food lines, roles, look-alikes, bare rock and lessons: glade_pictures.py
    (glade.MEETING_PANELS, "glade_pictures:make_who_meets_whom"),
    (glade.FEEDER_PANELS, "glade_pictures:make_self_feeders"),
    (glade.CHAIN_PANELS, "glade_pictures:make_food_lines"),
    (glade.ROLE_PANELS, "glade_pictures:make_four_roles"),
    (glade.LOOK_PANELS, "glade_pictures:make_look_alikes"),
    (glade.ROCK_PANELS, "glade_pictures:make_bare_rock_years"),
    (glade.LESSON_PANELS, "glade_pictures:make_bird_lessons"),
    # the ovary, herds on islands and pea seeds: ledger_pictures.py
    (ledger.OVARY_PLATES, "ledger_pictures:make_ovary_tour"),
    (ledger.HERD_PANELS, "ledger_pictures:make_island_deer"),
    (ledger.PEA_PANELS, "ledger_pictures:make_two_trait_peas"),
    # blood families, rabbit litters, dominance rules, Darwin's points and gene pools: burrow_pictures.py
    (burrow.FAMILY_PANELS, "burrow_pictures:make_blood_family_trees"),
    (burrow.LITTER_PANELS, "burrow_pictures:make_litter_colours"),
    (burrow.RULE_PANELS, "burrow_pictures:make_three_rules"),
    (burrow.DARWIN_PANELS, "burrow_pictures:make_darwin_points"),
    (burrow.POOL_PANELS, "burrow_pictures:make_pool_of_alleles"),
    # shares, allele tiles, ratios, flower grids and chromosome pairs: offspring_pictures.py
    (offspring.SHARE_PANELS, "offspring_pictures:make_dominant_in_all"),
    (offspring.TILE_PANELS, "offspring_pictures:make_allele_tiles"),
    (offspring.RATIO_PANELS, "offspring_pictures:make_ratio_bars"),
    (offspring.GRID_PANELS, "offspring_pictures:make_flower_grids"),
    (offspring.PRIME_PANELS, "offspring_pictures:make_prime_pairs"),
    # organ signals, formulas, growth hormone, thyroid faults and triggers: envoy_pictures.py
    (envoy.SIGNAL_PANELS, "envoy_pictures:make_signals_from_organs"),
    (envoy.FORMULA_PANELS, "envoy_pictures:make_messenger_formulas"),
    (envoy.GROWTH_PANELS, "envoy_pictures:make_growth_hormone_ages"),
    (envoy.FAULT_PANELS, "envoy_pictures:make_thyroid_loop_faults"),
    (envoy.TRIGGER_PANELS, "envoy_pictures:make_what_triggers_release"),
    # isolation, chance, sarcomeres, moving cells and wing strokes: wingbeat_pictures.py
    (wingbeat.ISOLATION_PANELS, "wingbeat_pictures:make_apart_by_what"),
    (wingbeat.EVENT_PANELS, "wingbeat_pictures:make_chance_or_choice"),
    (wingbeat.LENGTH_PANELS, "wingbeat_pictures:make_sarcomere_lengths"),
    (wingbeat.MOVER_PANELS, "wingbeat_pictures:make_moving_by_what"),
    (wingbeat.STROKE_PANELS, "wingbeat_pictures:make_bee_wing_strokes"),
    # sorted cells, glucose tubes, a protein blot, sprouting beans and food tests: assay_pictures.py
    (assay.SORTED_PLATES, "assay_pictures:make_sorted_fish_cells"),
    (assay.TUBE_PANELS, "assay_pictures:make_glucose_tube_curves"),
    (assay.LANE_PLATES, "assay_pictures:make_blot_of_cell_parts"),
    (assay.SPROUT_PANELS, "assay_pictures:make_sprouting_bean_tubes"),
    (assay.RESULT_PANELS, "assay_pictures:make_three_food_tests"),
    # sperm cuts, a stopped chain, giant molecules, kinds of cells and endosperm: bristle_pictures.py
    (bristle.SECTION_PANELS, "bristle_pictures:make_sperm_cross_cuts"),
    (bristle.CHAIN_PANELS, "bristle_pictures:make_chain_stoppers"),
    (bristle.GIANT_PANELS, "bristle_pictures:make_chains_and_brushes"),
    (bristle.KIND_PANELS, "bristle_pictures:make_cell_or_not"),
    (bristle.ENDOSPERM_PANELS, "bristle_pictures:make_endosperm_alleles"),
    # the gut, a cow's stomach, digestion steps, breathing and vessels at the heart: canal_pictures.py
    (canal.GUT_PLATES, "canal_pictures:make_numbered_gut"),
    (canal.CHAMBER_PLATES, "canal_pictures:make_cow_stomach_chambers"),
    (canal.STEP_PANELS, "canal_pictures:make_digesting_steps"),
    (canal.BREATH_PANELS, "canal_pictures:make_how_air_gets_in"),
    (canal.VESSEL_PLATES, "canal_pictures:make_vessels_at_the_heart"),
    # uptake bars, leaf stalks, X chromosomes, hair and sight genes, and defending cells: carrier_pictures.py
    (carrier.UPTAKE_PANELS, "carrier_pictures:make_uptake_with_poison"),
    (carrier.STALK_PANELS, "carrier_pictures:make_leaf_stalk_lengths"),
    (carrier.SON_PANELS, "carrier_pictures:make_sons_with_two_genes"),
    (carrier.PEOPLE_PANELS, "carrier_pictures:make_hair_and_sight_genes"),
    (carrier.DEFENDER_PANELS, "carrier_pictures:make_four_defenders"),
    # sleeping seeds, bracts, embryo sacs, fruits and an anther: husk_pictures.py
    (husk.WAKER_PANELS, "husk_pictures:make_seed_wakers"),
    (husk.SHOWY_PANELS, "husk_pictures:make_bracts_or_petals"),
    (husk.STAGE_PANELS, "husk_pictures:make_sac_growth_stages"),
    (husk.FRUIT_PANELS, "husk_pictures:make_four_fruit_kinds"),
    (husk.ANTHER_PLATES, "husk_pictures:make_anther_cut"),
    # an antibody curve, plant movements, auxin, plant stress and a neuron: tendril_pictures.py
    (tendril.CURVE_PLATES, "tendril_pictures:make_response_curve_points"),
    (tendril.MOVE_PANELS, "tendril_pictures:make_plant_moves"),
    (tendril.SHOOT_PANELS, "tendril_pictures:make_auxin_in_four_shoots"),
    (tendril.STRESS_PANELS, "tendril_pictures:make_stress_answers"),
    (tendril.NEURON_PLATES, "tendril_pictures:make_neuron_parts"),
    # synapses, the spinal cord, pupils and pulse, head nerves and voltage traces: ganglion_pictures.py
    (ganglion.SYNAPSE_PANELS, "ganglion_pictures:make_synapse_faults"),
    (ganglion.CORD_PLATES, "ganglion_pictures:make_spinal_cord_cut"),
    (ganglion.PUPIL_PANELS, "ganglion_pictures:make_pupil_and_pulse"),
    (ganglion.NERVE_PANELS, "ganglion_pictures:make_four_head_nerves"),
    (ganglion.TRACE_PANELS, "ganglion_pictures:make_four_voltage_traces"),
    # speech areas, a brain section, cells and viruses, fungi and body plans: spore_pictures.py
    (spore.SPEECH_PLATES, "spore_pictures:make_speech_areas"),
    (spore.MIDLINE_PLATES, "spore_pictures:make_brain_midline"),
    (spore.CELL_PANELS, "spore_pictures:make_cells_and_viruses"),
    (spore.SPORE_PANELS, "spore_pictures:make_spore_makers"),
    (spore.PLAN_PANELS, "spore_pictures:make_four_body_plans"),
    # filter pressures, ions, urine, mixed viruses and a yeast message: chimera_pictures.py
    (chimera.FILTER_PANELS, "chimera_pictures:make_through_the_filter"),
    (chimera.ION_PANELS, "chimera_pictures:make_salts_in_and_out"),
    (chimera.WATER_PANELS, "chimera_pictures:make_water_and_urine"),
    (chimera.PHAGE_PANELS, "chimera_pictures:make_mixed_phage"),
    (chimera.MESSAGE_PANELS, "chimera_pictures:make_yeast_message"),
    # protists, a moss and seeds, hydra, a body in the cold and pipe cells: polyp_pictures.py
    (polyp.PROTIST_PANELS, "polyp_pictures:make_partner_or_thief"),
    (polyp.PART_PANELS, "polyp_pictures:make_moss_and_seeds"),
    (polyp.HYDRA_PANELS, "polyp_pictures:make_polyp_life"),
    (polyp.CHILL_PANELS, "polyp_pictures:make_cold_body"),
    (polyp.PIPE_PANELS, "polyp_pictures:make_two_pipe_cells"),
    # roots and stems, wet leaves, thickening, warming curves and wood cells: phloem_pictures.py
    (phloem.CUT_PANELS, "phloem_pictures:make_root_and_stem_cuts"),
    (phloem.LEAF_PANELS, "phloem_pictures:make_wet_and_dry_leaf"),
    (phloem.GROWTH_PANELS, "phloem_pictures:make_growing_wider"),
    (phloem.CURVE_PANELS, "phloem_pictures:make_warming_curves"),
    (phloem.WOOD_PLATES, "phloem_pictures:make_water_pipe_walls"),
    # plasmids, copying DNA, the light reactions, the Calvin cycle and sugars: stroma_pictures.py
    (stroma.PLASMID_PANELS, "stroma_pictures:make_plasmid_uses"),
    (stroma.COPY_PANELS, "stroma_pictures:make_copying_in_a_tube"),
    (stroma.LIGHT_PLATES, "stroma_pictures:make_water_splitting"),
    (stroma.CYCLE_PLATES, "stroma_pictures:make_calvin_products"),
    (stroma.SUGAR_PANELS, "stroma_pictures:make_sugar_in_the_sieve"),
    # food tissue, flows, water potential, a sperm gel and cycle signals: sieve_pictures.py
    (sieve.BAST_PLATES, "sieve_pictures:make_food_pipe_tissue"),
    (sieve.FLOW_PANELS, "sieve_pictures:make_up_and_down_pipes"),
    (sieve.PSI_PANELS, "sieve_pictures:make_water_potential_steps"),
    (sieve.LANE_PANELS, "sieve_pictures:make_sperm_gel_lanes"),
    (sieve.SIGNAL_PANELS, "sieve_pictures:make_four_cycle_signals"),
    # embryo ages, a sperm, an egg's coats, a tadpole and a chick's sacs: zona_pictures.py
    (zona.AGE_PANELS, "zona_pictures:make_human_embryo_ages"),
    (zona.SPERM_PLATES, "zona_pictures:make_four_parts_of_a_sperm"),
    (zona.COAT_PLATES, "zona_pictures:make_egg_coats"),
    (zona.LAYER_PLATES, "zona_pictures:make_frog_layers"),
    (zona.SAC_PLATES, "zona_pictures:make_four_chick_sacs"),
    # an early chick, marked fish, survival, logistic growth and salt licks: streak_pictures.py
    (streak.STREAK_PLATES, "streak_pictures:make_primitive_streak"),
    (streak.CATCH_PANELS, "streak_pictures:make_mark_and_recapture"),
    (streak.SURVIVAL_PANELS, "streak_pictures:make_three_survival_curves"),
    (streak.LOGISTIC_PLATES, "streak_pictures:make_logistic_places"),
    (streak.LICK_PANELS, "streak_pictures:make_salt_lick_changes"),
    # feeding, partners, barriers, learning and mixed chromosomes: detritus_pictures.py
    (detritus.EATER_PANELS, "detritus_pictures:make_detritus_eaters"),
    (detritus.PARTNER_PANELS, "detritus_pictures:make_forest_partners"),
    (detritus.BARRIER_PANELS, "detritus_pictures:make_snail_barriers"),
    (detritus.LEARNING_PANELS, "detritus_pictures:make_four_learnings"),
    (detritus.MIX_PANELS, "detritus_pictures:make_mixing_or_not"),
    # cross counts, parting chromosomes, pea crosses, coins and two-trait counts: mosaic_pictures.py
    (mosaic.COUNT_PANELS, "mosaic_pictures:make_four_cross_counts"),
    (mosaic.PARTING_PANELS, "mosaic_pictures:make_four_partings"),
    (mosaic.CROSS_PANELS, "mosaic_pictures:make_four_pea_crosses"),
    (mosaic.COIN_PANELS, "mosaic_pictures:make_coins_in_pairs"),
    (mosaic.TRAIT_PANELS, "mosaic_pictures:make_two_trait_counts"),
    # blood alleles, mixed flowers, tall and pink plants, viruses and shifting alleles: allele_pictures.py
    (allele.BLOOD_PANELS, "allele_pictures:make_abo_allele_pairs"),
    (allele.FLOWER_PANELS, "allele_pictures:make_four_mixed_offspring"),
    (allele.YOUNG_PANELS, "allele_pictures:make_tall_pink_offspring"),
    (allele.VIRUS_PANELS, "allele_pictures:make_four_virus_kinds"),
    (allele.SHIFT_PANELS, "allele_pictures:make_four_ways_alleles_shift"),
    # adaptation, fossils, a muscle on bone, nerves and long exercise: sinew_pictures.py
    (sinew.CHANGE_PANELS, "sinew_pictures:make_adapted_or_not"),
    (sinew.ROCK_PLATES, "sinew_pictures:make_rock_layers"),
    (sinew.MUSCLE_PLATES, "sinew_pictures:make_muscle_tendon_bone"),
    (sinew.MOVER_PANELS, "sinew_pictures:make_what_each_nerve_moves"),
    (sinew.HOUR_PANELS, "sinew_pictures:make_sugar_and_glucagon"),
    # hormone entry, a steroid cell, pituitary targets, the gut and tadpoles: frogling_pictures.py
    (frogling.ENTRY_PANELS, "frogling_pictures:make_how_hormones_enter"),
    (frogling.STEROID_PLATES, "frogling_pictures:make_steroid_making_cell"),
    (frogling.TARGET_PANELS, "frogling_pictures:make_front_pituitary_targets"),
    (frogling.ACID_PLATES, "frogling_pictures:make_gut_hormone_triggers"),
    (frogling.TADPOLE_PANELS, "frogling_pictures:make_tadpoles_and_thyroid"),
    # inner digestion, a sugar coat, carriers, an electron chain and enzyme jobs: lysosome_pictures.py
    (lysosome.ROUTE_PLATES, "lysosome_pictures:make_inside_digestion_route"),
    (lysosome.COAT_PLATES, "lysosome_pictures:make_sugar_coat_route"),
    (lysosome.STAGE_PANELS, "lysosome_pictures:make_carriers_by_stage"),
    (lysosome.CHAIN_PLATES, "lysosome_pictures:make_electron_chain_members"),
    (lysosome.JOB_PANELS, "lysosome_pictures:make_four_enzyme_jobs"),
    # fates of glucose, chromatids, sugar chains, two beakers and lipids: glycan_pictures.py
    (glycan.FATE_PANELS, "glycan_pictures:make_what_glucose_becomes"),
    (glycan.CHROMATID_PANELS, "glycan_pictures:make_count_the_chromatids"),
    (glycan.CHAIN_PANELS, "glycan_pictures:make_four_sugar_chains"),
    (glycan.BEAKER_PANELS, "glycan_pictures:make_cells_in_two_beakers"),
    (glycan.LIPID_PANELS, "glycan_pictures:make_four_lipid_shapes"),
    # four pedigrees, rabbit ears, patchy skin and three linked genes: patchwork_pictures.py
    (patchwork.FAMILY_PANELS, "patchwork_pictures:make_who_has_it_in_four_families"),
    (patchwork.EAR_PANELS, "patchwork_pictures:make_five_genes_for_ears"),
    (patchwork.SKIN_PANELS, "patchwork_pictures:make_patchy_skin_children"),
    (patchwork.SPOT_PANELS, "patchwork_pictures:make_spots_from_three_genes"),
    # gut tubes, milk at a villus, food cutters, a jar of lungs, germ meetings and vessel curves: villus_pictures.py
    (villus.TUBE_PANELS, "villus_pictures:make_work_of_four_tubes"),
    (villus.VILLUS_PLATES, "villus_pictures:make_milk_at_the_villus"),
    (villus.CUTTER_PANELS, "villus_pictures:make_cutters_of_food"),
    (villus.JAR_PANELS, "villus_pictures:make_balloon_jar_lungs"),
    (villus.MEETING_PANELS, "villus_pictures:make_two_meetings_with_a_germ"),
    (villus.VESSEL_PANELS, "villus_pictures:make_curves_along_the_vessels"),
    # ovary places, shared flowers, a mango and food for embryos: orchard_pictures.py
    (orchard.OVARY_PANELS, "orchard_pictures:make_ovary_above_or_below"),
    (orchard.SHARE_PANELS, "orchard_pictures:make_who_has_which_flowers"),
    (orchard.MANGO_PLATES, "orchard_pictures:make_mango_cut_open"),
    (orchard.STORE_PANELS, "orchard_pictures:make_stores_for_the_embryo"),
    # heart traces, a mimosa joint, plant signals, sprays, stomata and brainstem cuts: quiver_pictures.py
    (quiver.TRACE_PANELS, "quiver_pictures:make_four_heart_traces"),
    (quiver.MIMOSA_PLATES, "quiver_pictures:make_mimosa_joint"),
    (quiver.SIGNAL_PANELS, "quiver_pictures:make_bent_by_which_signal"),
    (quiver.SPRAY_PANELS, "quiver_pictures:make_four_sprays"),
    (quiver.HEIGHT_PANELS, "quiver_pictures:make_stomata_heights"),
    (quiver.CUT_PANELS, "quiver_pictures:make_cuts_in_the_brainstem"),
    # nerve routes, racing axons, synapses, cord cuts, sense paths and dark sight: axon_pictures.py
    (axon.CHAIN_ROUTE_PANELS, "axon_pictures:make_four_ways_out_of_the_cord"),
    (axon.AXON_PANELS, "axon_pictures:make_four_axons_race"),
    (axon.GAP_PANELS, "axon_pictures:make_clearing_the_gap"),
    (axon.CORD_PANELS, "axon_pictures:make_four_cuts_near_the_cord"),
    (axon.SENSE_PANELS, "axon_pictures:make_four_sense_paths"),
    (axon.DARK_PANELS, "axon_pictures:make_seeing_in_the_dark_curves"),
    # the inner ear, four genomes, two flasks and a mushroom: spawn_pictures.py
    (spawn.EAR_PLATES, "spawn_pictures:make_inner_ear_parts"),
    (spawn.GENOME_PANELS, "spawn_pictures:make_dna_of_four_kinds"),
    (spawn.FLASK_PANELS, "spawn_pictures:make_broth_with_and_without_cells"),
    (spawn.MUSHROOM_PLATES, "spawn_pictures:make_mushroom_parts"),
    # the kidney's sieve, duct pores, acid and base, and saving salt: renal_pictures.py
    (renal.PARTICLE_PANELS, "renal_pictures:make_sieve_in_the_kidney"),
    (renal.DUCT_PANELS, "renal_pictures:make_pores_in_the_duct_wall"),
    (renal.BLOOD_PANELS, "renal_pictures:make_acid_base_scales"),
    (renal.SALT_PLATES, "renal_pictures:make_salt_saving_chain"),
    # a plant's life wheel, larvae, skins, the codon wheel, copying enzymes and heat: codex_pictures.py
    (codex.CYCLE_PLATES, "codex_pictures:make_plant_life_wheel"),
    (codex.YOUNG_PANELS, "codex_pictures:make_young_of_four_phyla"),
    (codex.SKIN_KIND_PANELS, "codex_pictures:make_four_animal_skins"),
    (codex.CODON_PLATES, "codex_pictures:make_codon_wheel"),
    (codex.COPIER_PANELS, "codex_pictures:make_four_copying_enzymes"),
    (codex.HEAT_PANELS, "codex_pictures:make_best_heat_of_four_enzymes"),
    # how DNA gets into bacteria, ovary slices, a celery stalk and root xylem: shuttle_pictures.py
    (shuttle.ENTRY_PANELS, "shuttle_pictures:make_genes_into_bacteria"),
    (shuttle.SLICE_PANELS, "shuttle_pictures:make_carpels_in_a_slice"),
    (shuttle.CELERY_PLATES, "shuttle_pictures:make_celery_stalk_cut"),
    (shuttle.ARM_PANELS, "shuttle_pictures:make_arms_of_the_xylem"),
    # the chloroplast, blocked light flow, leaf sugars, pores by the clock and climbing water: lamella_pictures.py
    (lamella.ADDRESS_PLATES, "lamella_pictures:make_chloroplast_address"),
    (lamella.FLOW_PANELS, "lamella_pictures:make_light_flow_blocked"),
    (lamella.SUGAR_PANELS, "lamella_pictures:make_sugars_of_the_leaf"),
    (lamella.CLOCK_PANELS, "lamella_pictures:make_pores_by_day_and_night"),
    (lamella.DYE_PANELS, "lamella_pictures:make_dyed_white_flowers"),
    (lamella.CLIMB_PANELS, "lamella_pictures:make_four_ways_water_climbs"),
    # potted plants by pores and soil, pore width by the hour, and sugar spots: guttation_pictures.py
    (guttation.POT_PANELS, "guttation_pictures:make_four_potted_plants"),
    (guttation.PORE_DAY_PANELS, "guttation_pictures:make_pore_width_through_the_day"),
    (guttation.JUICE_PANELS, "guttation_pictures:make_sugar_spots_on_paper"),
    # sperm at the coat, dyed layers, germ-cell lifetimes, hormones, early stages and the waiting egg: nursery_pictures.py
    (nursery.SWIMMER_PANELS, "nursery_pictures:make_sperm_meet_the_coat"),
    (nursery.PAINT_PANELS, "nursery_pictures:make_dyed_layer_tadpoles"),
    (nursery.LIFETIME_PLATES, "nursery_pictures:make_egg_and_sperm_lifetimes"),
    (nursery.MEN_PANELS, "nursery_pictures:make_four_men_two_hormones"),
    (nursery.STRIP_PLATES, "nursery_pictures:make_follicle_over_lining"),
    (nursery.EARLY_PANELS, "nursery_pictures:make_cut_open_early_stages"),
    (nursery.WAITING_PANELS, "nursery_pictures:make_egg_waiting_in_the_tube"),
    # tree shapes, a lake, growth counts, survivors, rock to forest, and yearly growth: taiga_pictures.py
    (taiga.TREE_PANELS, "taiga_pictures:make_four_tree_shapes"),
    (taiga.LAKE_PLATES, "taiga_pictures:make_lake_cut_open"),
    (taiga.GROWTH_PANELS, "taiga_pictures:make_four_growth_counts"),
    (taiga.ALIVE_PANELS, "taiga_pictures:make_ten_young_over_time"),
    (taiga.ROCK_PLATES, "taiga_pictures:make_bare_rock_to_forest"),
    (taiga.YIELD_PANELS, "taiga_pictures:make_area_and_rate_bars"),
    # notochords, leaf traps, the salmon's trip and Mendel's bench: trapline_pictures.py
    (trapline.ROD_PANELS, "trapline_pictures:make_where_the_rod_lies"),
    (trapline.TRAP_PANELS, "trapline_pictures:make_four_leaf_traps"),
    (trapline.SALMON_PLATES, "trapline_pictures:make_salmon_round_trip"),
    (trapline.BENCH_PLATES, "trapline_pictures:make_mendel_pea_bench"),
    # bags of eggs, one-gene squares, trays of peas, sixty-four squares and pollen: punnett_pictures.py
    (punnett.BAG_PANELS, "punnett_pictures:make_gamete_marble_bags"),
    (punnett.SQUARE_PANELS, "punnett_pictures:make_one_gene_squares"),
    (punnett.TRAY_PANELS, "punnett_pictures:make_trays_of_sixteen_peas"),
    (punnett.MARKED_PANELS, "punnett_pictures:make_sixty_four_squares"),
    (punnett.GRAIN_PANELS, "punnett_pictures:make_pollen_grain_types"),
    # skulls, children of two flowers, allele slots, flower spikes and hybrid fates: hybrid_pictures.py
    (hybrid.SKULL_PANELS, "hybrid_pictures:make_four_skulls_side"),
    (hybrid.CHILD_PANELS, "hybrid_pictures:make_child_of_red_and_white"),
    (hybrid.SLOT_PANELS, "hybrid_pictures:make_allele_slots_in_a_cell"),
    (hybrid.SPIKE_PANELS, "hybrid_pictures:make_flower_spike_families"),
    (hybrid.HYBRID_PANELS, "hybrid_pictures:make_fate_of_a_hybrid_plant"),
    # DNA strips, chromosome sets, the gullet, arm poses and a crawling worm: crawler_pictures.py
    (crawler.YOUNG_DNA_PANELS, "crawler_pictures:make_parent_and_young_strips"),
    (crawler.SET_PANELS, "crawler_pictures:make_chromosome_sets_in_four_plants"),
    (crawler.GULLET_PLATES, "crawler_pictures:make_food_down_the_gullet"),
    (crawler.POSE_PANELS, "crawler_pictures:make_four_arm_poses"),
    (crawler.WORM_PLATES, "crawler_pictures:make_worm_on_the_move"),
    # glands of head and neck, waiting receptors, blood sugar, and one tadpole's answers: messenger_pictures.py
    (messenger.SENDER_PLATES, "messenger_pictures:make_four_messenger_glands"),
    (messenger.WAITING_PLATES, "messenger_pictures:make_where_the_receptor_waits"),
    (messenger.EVENING_PANELS, "messenger_pictures:make_sugar_through_the_night"),
    (messenger.SUGAR_MAP_PLATES, "messenger_pictures:make_sugar_after_a_meal"),
    (messenger.ANSWER_PLATES, "messenger_pictures:make_thyroxine_in_one_tadpole"),
    # POSN 2561 biology Q1-Q8: cilium_pictures.py
    (cilium.AIRWAY_PLATES, "cilium_pictures:make_airway_cells_cut_open"),
    (cilium.EVENT_PANELS, "cilium_pictures:make_four_events_in_a_cell"),
    (cilium.PILE_PANELS, "cilium_pictures:make_four_proton_piles"),
    (cilium.POLLEN_PANELS, "cilium_pictures:make_cells_that_make_pollen"),
    (cilium.LINE_PLATES, "cilium_pictures:make_dna_line_through_mitosis"),
    # POSN 2561 biology Q3-Q10: refuel_pictures.py
    (refuel.FUEL_PLATES, "refuel_pictures:make_four_fuels_one_road"),
    (refuel.STEP_PANELS, "refuel_pictures:make_four_carbon_reactions"),
    (refuel.ROAD_PLATES, "refuel_pictures:make_steps_without_oxygen"),
    (refuel.BLOCK_PANELS, "refuel_pictures:make_what_each_is_built_from"),
    (refuel.DRINK_PANELS, "refuel_pictures:make_four_drinks_close_up"),
    # POSN 2561 biology Q11-Q16: cellophane_pictures.py
    (cellophane.BAG_PANELS, "cellophane_pictures:make_bag_after_an_hour"),
    (cellophane.HAIR_PANELS, "cellophane_pictures:make_root_hair_in_four_soils"),
    (cellophane.SEX_PANELS, "cellophane_pictures:make_one_gene_on_the_x"),
    (cellophane.CHART_PANELS, "cellophane_pictures:make_classes_of_a_trait"),
    (cellophane.HEAD_PANELS, "cellophane_pictures:make_four_heads_of_hair"),
    (cellophane.COUPLE_PANELS, "cellophane_pictures:make_four_sight_couples"),
    # POSN 2561 biology Q17-Q20: thirst_pictures.py
    (thirst.WATER_PANELS, "thirst_pictures:make_four_water_dials"),
    (thirst.AXIS_PANELS, "thirst_pictures:make_four_thyroid_axes"),
    (thirst.WORK_PANELS, "thirst_pictures:make_four_hormones_at_work"),
    (thirst.LOBE_PLATES, "thirst_pictures:make_organs_around_the_pituitary"),
    # POSN 2561 biology Q21-Q30: letdown_pictures.py
    (letdown.MILK_PLATES, "letdown_pictures:make_milk_on_request"),
    (letdown.ARM_PANELS, "letdown_pictures:make_balloon_arm_models"),
    (letdown.TISSUE_PANELS, "letdown_pictures:make_three_muscles_and_a_tendon"),
    (letdown.SUGAR_PLATES, "letdown_pictures:make_where_high_sugar_hurts"),
    (letdown.NEPHRON_PLATES, "letdown_pictures:make_nephron_with_its_vessels"),
    # POSN 2561 biology Q22-Q28: disguise_pictures.py
    (disguise.FRAME_PANELS, "disguise_pictures:make_four_ways_to_hold_a_body"),
    (disguise.GUISE_PANELS, "disguise_pictures:make_stems_in_disguise"),
    (disguise.WALL_PANELS, "disguise_pictures:make_four_walls_by_thickness"),
    (disguise.ORIGIN_PANELS, "disguise_pictures:make_where_roots_start"),
    (disguise.PORE_PANELS, "disguise_pictures:make_pores_above_and_below"),
    # POSN 2561 biology Q31-Q40: oxalate_pictures.py
    (oxalate.STONE_PLATES, "oxalate_pictures:make_oxalate_from_leaf_to_stone"),
    (oxalate.KEEPER_PANELS, "oxalate_pictures:make_four_keepers_of_water_and_salt"),
    (oxalate.SIGN_PANELS, "oxalate_pictures:make_four_signs_after_a_pill"),
    (oxalate.EYE_PLATES, "oxalate_pictures:make_where_the_nerve_leaves_the_eye"),
    (oxalate.TONGUE_PANELS, "oxalate_pictures:make_four_tongue_maps"),
    # POSN 2561 biology Q33-Q39: gateway_pictures.py
    (gateway.NEURON_PANELS, "gateway_pictures:make_count_the_arms_of_a_neuron"),
    (gateway.MOMENT_PANELS, "gateway_pictures:make_gates_at_four_moments"),
    (gateway.DRUG_PANELS, "gateway_pictures:make_spikes_under_four_drugs"),
    (gateway.CHAIN_PLATES, "gateway_pictures:make_two_chains_from_the_cord"),
    (gateway.KEY_PANELS, "gateway_pictures:make_four_messengers_on_their_locks"),
    # POSN 2561 biology Q41-Q47: zoospore_pictures.py
    (zoospore.CELL_PANELS, "zoospore_pictures:make_who_has_a_nucleus"),
    (zoospore.HOME_PANELS, "zoospore_pictures:make_where_four_protists_live"),
    (zoospore.SPORE_PANELS, "zoospore_pictures:make_spores_that_swim_or_drift"),
    (zoospore.SLICE_PANELS, "zoospore_pictures:make_four_bodies_cut_across"),
    (zoospore.ANIMAL_PANELS, "zoospore_pictures:make_four_animals_of_the_shore"),
    # POSN 2561 biology Q44-Q50: conifer_pictures.py
    (conifer.PLANT_PANELS, "conifer_pictures:make_four_plant_signs"),
    (conifer.KEY_PLATES, "conifer_pictures:make_walk_through_the_key"),
    (conifer.TREE_PLATES, "conifer_pictures:make_animal_tree_with_numbers"),
    (conifer.TWIG_PLATES, "conifer_pictures:make_twig_cut_lengthways"),
    (conifer.ORGAN_PANELS, "conifer_pictures:make_stems_and_roots_cut_across"),
    # POSN 2561 biology Q51-Q55: carpel_pictures.py
    (carpel.CYCLE_PLATES, "carpel_pictures:make_round_the_plant_life_cycle"),
    (carpel.OVULE_PLATES, "carpel_pictures:make_ovule_as_the_tube_arrives"),
    (carpel.FRUIT_PANELS, "carpel_pictures:make_from_flower_to_four_fruits"),
    (carpel.HORMONE_PANELS, "carpel_pictures:make_plain_and_treated_plants"),
    (carpel.MOVE_PANELS, "carpel_pictures:make_what_makes_plants_move"),
    # POSN 2561 biology Q56-Q60: waterweed_pictures.py
    (waterweed.LAMP_PANELS, "waterweed_pictures:make_one_leaf_under_four_lamps"),
    (waterweed.TRADE_PLATES, "waterweed_pictures:make_what_a_leaf_takes_and_gives"),
    (waterweed.FIELD_PANELS, "waterweed_pictures:make_which_plant_works_hardest"),
    (waterweed.JAR_PANELS, "waterweed_pictures:make_counting_waterweed_bubbles"),
    (waterweed.PIPE_PLATES, "waterweed_pictures:make_living_and_dead_pipe_cells"),
    # POSN 2561 biology Q61-Q70: lignin_pictures.py
    (lignin.LIGNIN_PANELS, "lignin_pictures:make_four_pipe_walls_under_suction"),
    (lignin.LEAF_PANELS, "lignin_pictures:make_leaves_losing_water"),
    (lignin.STAGE_PANELS, "lignin_pictures:make_early_embryo_stages"),
    (lignin.GROWTH_PANELS, "lignin_pictures:make_small_to_grown_in_four_animals"),
    (lignin.CHAIN_PANELS, "lignin_pictures:make_four_food_chains_to_sort"),
    # POSN 2561 biology Q63-Q69: follicle_pictures.py
    (follicle.MONTH_PLATES, "follicle_pictures:make_four_hormones_of_the_month"),
    (follicle.HELP_PANELS, "follicle_pictures:make_where_sperm_meets_egg_with_help"),
    (follicle.OVARY_PANELS, "follicle_pictures:make_ovaries_of_big_and_small_litters"),
    (follicle.PLACENTA_PLATES, "follicle_pictures:make_across_the_placenta"),
    (follicle.EGG_PLATES, "follicle_pictures:make_inside_a_hen_egg_with_embryo"),
    # POSN 2561 biology Q71-Q75: sulphur_pictures.py
    (sulphur.COUNT_PANELS, "sulphur_pictures:make_four_ways_to_count_life"),
    (sulphur.MAP_PANELS, "sulphur_pictures:make_nests_seen_from_above"),
    (sulphur.TRAVEL_PANELS, "sulphur_pictures:make_how_far_four_elements_go"),
    (sulphur.STORE_PLATES, "sulphur_pictures:make_where_sulphur_is_kept"),
    (sulphur.SOURCE_PANELS, "sulphur_pictures:make_four_sources_of_warming_gas"),
    # POSN 2561 biology Q76-Q80: peapod_pictures.py
    (peapod.SIGNAL_PANELS, "peapod_pictures:make_four_signals_between_animals"),
    (peapod.MENDEL_PANELS, "peapod_pictures:make_mendels_four_steps"),
    (peapod.LOCUS_PANELS, "peapod_pictures:make_alleles_on_their_places"),
    (peapod.PEA_PANELS, "peapod_pictures:make_sixteen_peas_sorted"),
    (peapod.CROSS_PANELS, "peapod_pictures:make_sixteen_pea_plants_from_a_cross"),
    # POSN 2561 biology Q84-Q88: helix_pictures.py
    (helix.RABBIT_PANELS, "helix_pictures:make_rabbits_and_their_alleles"),
    (helix.STRAND_PLATES, "helix_pictures:make_short_piece_of_dna"),
    (helix.CODON_PANELS, "helix_pictures:make_codons_and_what_they_say"),
    (helix.ENZYME_PANELS, "helix_pictures:make_enzymes_on_a_piece_of_dna"),
    (helix.TUBE_PANELS, "helix_pictures:make_four_tubes_for_copying_dna"),
    # POSN 2561 biology Q81-Q90: snapdragon_pictures.py
    (snapdragon.GAMETE_PANELS, "snapdragon_pictures:make_kinds_of_sex_cell"),
    (snapdragon.SQUARE_PANELS, "snapdragon_pictures:make_four_squares_of_one_gene"),
    (snapdragon.PETAL_PANELS, "snapdragon_pictures:make_sixteen_flowers_from_a_cross"),
    (snapdragon.LIMB_PANELS, "snapdragon_pictures:make_limbs_with_and_without_shared_bones"),
    (snapdragon.DRIFT_PANELS, "snapdragon_pictures:make_beetles_before_and_after"),
    # POSN 2561 biology Q91-Q99: giraffe_pictures.py
    (giraffe.IDEA_PANELS, "giraffe_pictures:make_darwins_giraffes"),
    (giraffe.POOL_PANELS, "giraffe_pictures:make_hundred_people_and_one_gene"),
    (giraffe.GAS_PANELS, "giraffe_pictures:make_how_four_animals_take_in_oxygen"),
    (giraffe.LOOP_PANELS, "giraffe_pictures:make_four_ways_blood_moves"),
    (giraffe.GUT_PANELS, "giraffe_pictures:make_four_simple_guts"),
    # POSN 2561 biology Q94-Q100: plasma_pictures.py
    (plasma.SAC_PLATES, "plasma_pictures:make_bird_and_human_breathing"),
    (plasma.MAKER_PLATES, "plasma_pictures:make_unborn_child_and_its_organs"),
    (plasma.FLUID_PANELS, "plasma_pictures:make_four_fluids_of_the_body"),
    (plasma.RH_PANELS, "plasma_pictures:make_mother_and_unborn_child_blood"),
    (plasma.MUCUS_PANELS, "plasma_pictures:make_stomach_lining_in_four_people"),
)

# pyplot keeps global state; one drawing at a time. Drawing is rare — each
# picture is drawn once per container — so this never becomes a queue.
_LOCK = threading.Lock()


@lru_cache(maxsize=1)
def registry() -> dict[str, tuple[object, str]]:
    """asset id -> (spec, "module:function")."""
    out: dict[str, tuple[object, str]] = {}
    for specs, drawer in FAMILIES:
        for spec in specs:
            out.setdefault(spec.asset_id, (spec, drawer))
    return out


def knows(asset_id: str) -> bool:
    return asset_id in registry()


def diagram_path(asset_id: str) -> Path | None:
    """The PNG for a generated diagram, drawing it first if needed; None if unknown."""
    entry = registry().get(asset_id)
    if entry is None:
        return None
    path = output_dir() / f"{asset_id}.png"
    if path.is_file():
        return path
    spec, drawer = entry
    module, func = drawer.split(":")
    draw = getattr(importlib.import_module(_DRAW + module), func)
    with _LOCK:
        if not path.is_file():
            draw(spec)
    return path
