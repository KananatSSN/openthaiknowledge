"""What the protist, moss-and-seed, hydra, cold-weather and pipe-cell plates show.

Drawn by ``otk.pictures.polyp_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

PROTISTS = {"slime": "a creeping mass with many nuclei and no walls", "volvox": "a ball of many green cells", "termite": "digests wood inside a termite and is fed in return", "diatom": "a glass box with brown pigment"}
#: Plant parts: (what it is, chromosome sets of its main tissue, what covers its seed).
PARTS = {"shoot": ("leafy moss plant", 1, "no seed"), "stalk": ("moss stalk and capsule", 2, "no seed"), "ginkgo": ("ginkgo seed", 2, "naked"), "longan": ("longan fruit", 2, "in a fruit")}
HYDRAS = {"bud": "a copy grows from the side", "sexual": "makes eggs and sperm", "eating": "the mouth takes prey into the body space", "emptying": "waste leaves by the mouth"}
CHILLS = {"skin": "vessels of the skin narrow", "adrenal": "glands on the kidneys release epinephrine", "thyroid": "gland in the neck releases thyroid hormone", "muscle": "muscles shiver"}
#: Plant cells when ripe: (has a nucleus, has a thick second wall, end wall).
PIPES = {"sieve": (False, False, "sieve plate"), "vessel": (False, True, "open"), "tracheid": (False, True, "pits only"), "plain": (True, False, "closed")}

PROTIST_PANELS = balanced("partner_or_thief", tuple(PROTISTS))
PART_PANELS = balanced("moss_and_seeds", tuple(PARTS))
HYDRA_PANELS = balanced("polyp_life", tuple(HYDRAS))
CHILL_PANELS = balanced("cold_body", tuple(CHILLS))
PIPE_PANELS = balanced("two_pipe_cells", tuple(PIPES))
