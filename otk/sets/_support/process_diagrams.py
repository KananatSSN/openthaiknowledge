"""What the junction, pathway, molecule, transport and inheritance plates show.

Drawn by ``otk.pictures.process_pictures``. A question reads its answer from the
same spec the picture is drawn from.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import permutations
from typing import NamedTuple

JUNCTIONS = ("tight", "desmosome", "gap", "hemidesmosome")
#: Where a breakdown product joins respiration, in pathway order.
ENTRY_POINTS = ("g3p", "pyruvate", "acetyl_coa", "krebs")
POLYMERS = ("cellulose", "chitin", "amylose", "glycogen")
STEROIDS = ("testosterone", "estradiol", "progesterone", "cholesterol")
TRANSPORTS = ("exocytosis", "pinocytosis", "phagocytosis", "pump")
MODES = ("AD", "AR", "XD", "XR")


class Marked(NamedTuple):
    """``parts[i]`` carries the number i + 1, or is drawn in panel "ABCD"[i]."""
    asset_id: str
    parts: tuple[str, ...]


class Crosses(NamedTuple):
    """Pooled families. Each cross is (affected parent, share of sons, share of daughters)."""
    asset_id: str
    mode: str
    crosses: tuple[tuple[str, Fraction, Fraction], ...]


class PolygeneBars(NamedTuple):
    """F2 of a cross between the two extremes, for ``pairs`` additive gene pairs."""
    asset_id: str
    pairs: int


def _marked(prefix: str, parts: tuple[str, ...]) -> tuple[Marked, ...]:
    return tuple(Marked(f"{prefix}_{''.join(str(parts.index(p) + 1) for p in order)}", order)
                 for order in permutations(parts))


CELL_JUNCTIONS = _marked("cell_junctions", JUNCTIONS)
RESPIRATION_MAPS = _marked("respiration_map", ENTRY_POINTS)
POLYMER_PANELS = _marked("polymer_panels", POLYMERS)
STEROID_PANELS = _marked("steroid_panels", STEROIDS)
TRANSPORT_PANELS = _marked("transport_panels", TRANSPORTS)

_HALF, _ALL, _NONE = Fraction(1, 2), Fraction(1), Fraction(0)
# (mode, affected father's sons and daughters, affected mother's sons and daughters)
_POOLED = (
    ("AD", (_ALL, _ALL), (_ALL, _ALL)),
    ("AD", (_HALF, _HALF), (_HALF, _HALF)),
    ("AR", (_NONE, _NONE), (_NONE, _NONE)),
    ("XD", (_NONE, _ALL), (_ALL, _ALL)),
    ("XD", (_NONE, _ALL), (_HALF, _HALF)),
    ("XR", (_NONE, _NONE), (_ALL, _NONE)),
)


def _crosses() -> tuple[Crosses, ...]:
    out = []
    for mode, father, mother in _POOLED:
        pair = (("father", *father), ("mother", *mother))
        for crosses in (pair, pair[::-1]):
            out.append(Crosses(f"inheritance_crosses_{len(out) + 1}", mode, crosses))
    return tuple(out)


INHERITANCE_CROSSES = _crosses()
POLYGENE_BARS = tuple(PolygeneBars(f"polygene_bars_{n}", n) for n in (2, 3, 4))


# ---- steroid skeletons ------------------------------------------------------
# Atoms are named by their steroid number; a bond is (atom, atom, order). The
# plate draws this graph and the check for Q13 counts its formula, so a wrong
# drawing cannot agree with the right name.

_RINGS = ((1, 2), (2, 3), (3, 4), (4, 5), (5, 10), (10, 1), (5, 6), (6, 7), (7, 8), (8, 9),
          (9, 10), (9, 11), (11, 12), (12, 13), (13, 14), (14, 8), (13, 17), (17, 16), (16, 15),
          (15, 14), (13, 18))
_SIDE_CHAIN = ((17, 20), (20, 21), (20, 22), (22, 23), (23, 24), (24, 25), (25, 26), (25, 27))


def steroid_bonds(name: str) -> tuple[tuple[int | str, int | str, int], ...]:
    double = {"testosterone": {(4, 5)}, "estradiol": {(1, 2), (3, 4), (5, 10)},
              "progesterone": {(4, 5)}, "cholesterol": {(5, 6)}}[name]
    extra = {
        "testosterone": ((10, 19, 1), (3, "O3", 2), (17, "O17", 1)),
        "estradiol": ((3, "O3", 1), (17, "O17", 1)),
        "progesterone": ((10, 19, 1), (3, "O3", 2), (17, 20, 1), (20, 21, 1), (20, "O20", 2)),
        "cholesterol": ((10, 19, 1), (3, "O3", 1), *((a, b, 1) for a, b in _SIDE_CHAIN)),
    }[name]
    return tuple((a, b, 2 if (a, b) in double else 1) for a, b in _RINGS) + extra
