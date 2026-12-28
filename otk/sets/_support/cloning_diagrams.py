"""What the PCR, gel, plasmid and restriction-map plates show.

Drawn by ``otk.pictures.cloning_pictures``. A question reads its answer from the same spec
the picture is drawn from.
"""

from __future__ import annotations

from random import Random
from typing import NamedTuple

from .molecule_diagrams import balanced

PAIR = str.maketrans("ACGT", "TGCA")
PRIMER = 10


class PcrCard(NamedTuple):
    """One strand 5' to 3'; ``reverse`` is written 3' to 5', as it lies on that strand."""
    asset_id: str
    sequence: str
    forward: str
    reverse: str


def _card(number: int, start: int, stop: int, trap: int) -> PcrCard:
    """A product from base ``start`` to ``stop``; at ``trap`` the strand reads like the reverse primer."""
    rng = Random(690032 + number)
    while True:
        bases = [rng.choice("ACGT") for _ in range(150)]
        site = "".join(bases[stop - PRIMER:stop])
        reverse = site.translate(PAIR)
        bases[trap - PRIMER:trap] = reverse
        text = "".join(bases)
        forward = text[start - 1:start - 1 + PRIMER]
        if all(text.count(word) == 1 for word in (forward, site, reverse)) and forward.translate(PAIR) not in text:
            return PcrCard(f"pcr_template_{number}", text, forward, reverse)


PCR_CARDS = tuple(_card(k, *places) for k, places in enumerate(
    ((8, 97, 128), (13, 134, 104), (4, 88, 140), (17, 146, 95), (22, 121, 146), (6, 139, 77), (11, 110, 144), (19, 127, 90)), 1))

#: Amount of the (250 bp gene every plant has, 150 bp GMO product) in each sample's lane.
GEL_LANES = {"no_gmo": (3, 0), "trace_gmo": (3, 1), "most_dna": (5, 3), "most_gmo": (1, 3)}
#: Where a plasmid may be cut open for a gene, in degrees clockwise from the top.
PLASMID_SITES = {"in_amp": 300, "in_lacz": 50, "in_ori": 180, "in_spare": 112}
#: Sites on four plasmids of 3,000 bp.
PLASMID_SIZE = 3000
RESTRICTION_MAPS = {
    "near_e_long_h": {"NotI": (0,), "HindIII": (800, 2400), "EcoRI": (1300, 1700)},
    "near_e_short_h": {"NotI": (0,), "HindIII": (1200, 2600), "EcoRI": (1600, 2000)},
    "far_e_long_h": {"NotI": (0,), "HindIII": (800, 2400), "EcoRI": (1000, 2000)},
    "far_e_short_h": {"NotI": (0,), "HindIII": (1200, 2600), "EcoRI": (500, 1500)},
}

GEL_PLATES = balanced("gmo_gel", tuple(GEL_LANES))
PLASMID_PLATES = balanced("plasmid_sites", tuple(PLASMID_SITES))
MAP_PANELS = balanced("restriction_maps", tuple(RESTRICTION_MAPS))
