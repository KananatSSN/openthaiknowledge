"""What the cell-biology and genetics plates show (drawn by ``otk.pictures.cell_pictures``).

Each spec says which part carries which number or letter, so a question reads
its answer from the same data the picture is drawn from.
"""

from __future__ import annotations

from itertools import combinations, permutations
from random import Random
from typing import NamedTuple

UNENCLOSED = ("nucleolus", "ribosome", "centriole")
ENCLOSED = ("nucleus", "vacuole", "golgi", "lysosome", "mitochondrion")
PLANT_ONLY = ("cell_wall", "chloroplast", "plasmodesma")
SHARED = ("nucleus", "mitochondrion", "ribosome", "golgi")
# In the order they happen.
STAGES = ("prophase1", "metaphase1", "anaphase1", "metaphase2", "anaphase2", "telophase2")
COMPARTMENTS = ("intermembrane", "matrix", "lumen", "stroma")


class LabelledCell(NamedTuple):
    """Four structures numbered 1-4; ``labels`` pairs each with its number."""
    asset_id: str
    labels: tuple[tuple[str, int], ...]

    def parts(self) -> tuple[str, ...]:
        """The structures in number order."""
        return tuple(part for part, _ in sorted(self.labels, key=lambda pair: pair[1]))


class MeiosisPanels(NamedTuple):
    """Four stages, shown as panels A-D in this order."""
    asset_id: str
    stages: tuple[str, ...]


class AtpOrganelles(NamedTuple):
    asset_id: str
    labels: tuple[tuple[str, str], ...]


class OsmosisGraph(NamedTuple):
    asset_id: str
    trend: str


class LinkagePair(NamedTuple):
    asset_id: str
    phases: tuple[str, str]


def _cells(kind: str, odd: tuple[str, ...], rest: tuple[str, ...]) -> tuple[LabelledCell, ...]:
    """Every choice of one ``odd`` structure and three of the ``rest``, numbered at random."""
    rng = Random(2560)
    out = []
    for one in odd:
        for others in combinations(rest, 3):
            numbers = [1, 2, 3, 4]
            rng.shuffle(numbers)
            labels = tuple(zip((one, *others), numbers))
            out.append(LabelledCell(f"cell_{kind}_plate_{len(out) + 1}", labels))
    return tuple(out)


def _panels() -> tuple[MeiosisPanels, ...]:
    """Each set of four stages twice, in two different scrambled orders."""
    rng = Random(4)
    out = []
    for chosen in combinations(STAGES, 4):
        scrambled = [p for p in permutations(chosen) if p != chosen]
        for stages in rng.sample(scrambled, 2):
            out.append(MeiosisPanels(f"meiosis_panels_{len(out) + 1}", stages))
    return tuple(out)


ANIMAL_CELLS = _cells("animal", UNENCLOSED, ENCLOSED)
PLANT_CELLS = _cells("plant", PLANT_ONLY, SHARED)
MEIOSIS_PANELS = _panels()
ATP_ORGANELLES = tuple(
    AtpOrganelles("atp_organelles_" + "".join(letters).lower(), tuple(zip(COMPARTMENTS, letters)))
    for letters in permutations("ABCD"))
OSMOSIS_GRAPHS = tuple(OsmosisGraph(f"osmosis_bag_{t}", t) for t in ("gain", "loss"))
LINKAGE_PAIRS = (LinkagePair("linkage_pairs_1", ("coupling", "repulsion")),
                 LinkagePair("linkage_pairs_2", ("repulsion", "coupling")))
