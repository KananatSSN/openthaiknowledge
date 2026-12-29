"""What the couple, plastic-eating bacteria, limb, flock, barrier and genotype plates show.

Drawn by ``otk.pictures.population_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from typing import NamedTuple

from .molecule_diagrams import balanced

#: Couples: (is the father bald?, is the mother bald?).
COUPLES = {"both_hair": (False, False), "father_bald": (True, False), "mother_bald": (False, True), "both_bald": (True, True)}
#: Ten cells at three times: (cells that digest PET, cells that cannot, dead cells).
PET_STORIES = {
    "darwin": ((2, 8, 0), (2, 0, 8), (10, 0, 0)),
    "lamarck": ((0, 10, 0), (10, 0, 0), (10, 0, 0)),
    "no_variant": ((0, 10, 0), (0, 0, 10), (0, 0, 0)),
    "no_plastic": ((2, 8, 0), (2, 8, 0), (2, 8, 0)),
}
#: Pairs of limbs: (same origin?, same job?).
LIMB_PAIRS = {"arm_ape": (True, True), "arm_bat": (True, False), "bird_butterfly": (False, True), "arm_butterfly": (False, False)}
BARRIERS = ("short_tube", "other_season", "embryo_dies", "sterile_hybrid")
#: Percent of plants that are (TT, Tt, tt).
GENOTYPES = {"p_04": (16, 48, 36), "p_06": (36, 48, 16), "p_02": (4, 32, 64), "unbalanced": (40, 24, 36)}


class Flock(NamedTuple):
    """One hundred sheep, ``black`` of them black (ww)."""
    asset_id: str
    black: int


COUPLE_PANELS = balanced("bald_couples", tuple(COUPLES))
PET_PANELS = balanced("pet_bacteria", tuple(PET_STORIES))
LIMB_PANELS = balanced("limb_pairs", tuple(LIMB_PAIRS))
FLOCKS = tuple(Flock(f"sheep_flock_{k}", k) for k in (1, 4, 9, 16, 36))
BARRIER_PANELS = balanced("species_barriers", BARRIERS)
GENOTYPE_PANELS = balanced("genotype_bars", tuple(GENOTYPES))
