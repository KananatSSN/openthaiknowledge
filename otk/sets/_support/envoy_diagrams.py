"""What the organ-signal, formula, growth-hormone, thyroid and trigger plates show.

Drawn by ``otk.pictures.envoy_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

import math

from .molecule_diagrams import balanced

SIGNALS = {"hormone": "a heart substance travels in the blood to a far vessel", "local": "a stomach cell acts on the cell beside it",
           "clotting": "a liver protein becomes an enzyme that makes fibrin", "nerve": "a nerve ending releases it onto a muscle"}
#: Ages (years) and growth hormone against the normal level 1.
GROWTH = {"normal": ((5, 1.0), (15, 1.0), (30, 1.0), (45, 1.0)), "giant": ((5, 2.3), (15, 2.4), (30, 1.1), (45, 1.0)),
          "acromegaly": ((5, 1.0), (15, 1.0), (30, 2.1), (45, 2.4)), "dwarf": ((5, 0.25), (15, 0.25), (30, 0.3), (45, 0.3))}
#: Thyroid faults: (thyroxine, TSH) against the normal level 1.
FAULTS = {"antibody": (1.8, 0.2), "no_iodine": (0.3, 1.8), "tumour": (1.8, 1.8), "failure": (0.3, 0.2)}
TRIGGERS = {"sugar": "glucose in the blood", "calcium": "calcium ions in the blood", "gland": "a hormone from another gland", "nerve": "a nerve impulse"}

SIGNAL_PANELS = balanced("signals_from_organs", tuple(SIGNALS))
GROWTH_PANELS = balanced("growth_hormone_ages", tuple(GROWTH))
FAULT_PANELS = balanced("thyroid_loop_faults", tuple(FAULTS))
TRIGGER_PANELS = balanced("what_triggers_release", tuple(TRIGGERS))


class Formula:
    """A skeletal formula: atoms at places (one unit is a bond) and the bonds between them."""

    def __init__(self):
        self.atoms: list[tuple[str, float, float, str]] = []          # element, x, y, hydrogens and charge
        self.bonds: list[tuple[int, int, int]] = []

    def atom(self, x: float, y: float, element: str = "C", rest: str = "") -> int:
        """Add an atom, or return the one already at this place."""
        for k, (_, u, v, _) in enumerate(self.atoms):
            if math.hypot(u - x, v - y) < 0.05:
                return k
        self.atoms.append((element, x, y, rest))
        return len(self.atoms) - 1

    def bond(self, a: int, b: int, order: int = 1) -> int:
        """Join two atoms once; returns the second."""
        if not any({a, b} == {p, q} for p, q, _ in self.bonds):
            self.bonds.append((a, b, order))
        return b

    def grow(self, a: int, dx: float, dy: float, element: str = "C", rest: str = "", order: int = 1) -> int:
        """Add an atom joined to ``a``."""
        return self.bond(a, self.atom(self.atoms[a][1] + dx, self.atoms[a][2] + dy, element, rest), order)

    def ring(self, x: float, y: float, sides: int, start: float, doubles=(), swaps=None) -> list[int]:
        """A regular ring; ``doubles`` are the edges with double bonds, ``swaps`` other elements."""
        r = 0.5 / math.sin(math.pi / sides)
        made = []
        for k in range(sides):
            t = math.radians(start + 360 * k / sides)
            made.append(self.atom(x + r * math.cos(t), y + r * math.sin(t), *(swaps or {}).get(k, ("C", ""))))
        for k in range(sides):
            self.bond(made[k], made[(k + 1) % sides], 2 if k in doubles else 1)
        return made

    def count(self, element: str) -> int:
        """How many atoms of an element are drawn."""
        return sum(atom[0] == element for atom in self.atoms)

    def rings(self) -> int:
        """Closed rings."""
        return len(self.bonds) - len(self.atoms) + 1


H, W = 0.5, math.sqrt(3) / 2


def _testosterone() -> Formula:
    f = Formula()
    a = f.ring(0, 0, 6, 30, doubles=(0,))
    f.ring(2 * W, 0, 6, 30)
    c = f.ring(3 * W, -1.5, 6, 30)
    d = f.ring(4 * W + 0.688, -1.5, 5, 0)
    f.grow(a[2], -W, H, "O", order=2)
    f.grow(a[5], 0, -1)
    f.grow(c[5], 0, -1)
    f.grow(d[4], 0.309, -0.951, "O", "H")
    return f


def _thyroxine() -> Formula:
    f = Formula()
    one = f.ring(0, 0, 6, 30, doubles=(0, 2, 4))
    f.grow(one[3], -W, -H, "O", "H")
    f.grow(one[2], -W, H, "I")
    f.grow(one[4], 0, -1, "I")
    link = f.grow(one[0], W, H, "O")
    two = f.ring(4 * W, 0, 6, 30, doubles=(0, 2, 4))
    f.bond(link, two[2])
    f.grow(two[1], 0, 1, "I")
    f.grow(two[3], -W, -H, "I")
    alpha = f.grow(f.grow(two[5], W, -H), W, H)
    f.grow(alpha, 0, 1, "N", "H₂")
    acid = f.grow(alpha, W, -H)
    f.grow(acid, 0, -1, "O", order=2)
    f.grow(acid, W, H, "O", "H")
    return f


def _glutamate() -> Formula:
    f = Formula()
    acid = f.grow(f.atom(0, 0, "O", "⁻"), W, -H)
    f.grow(acid, 0, -1, "O", order=2)
    alpha = f.grow(f.grow(f.grow(acid, W, H), W, -H), W, H)
    f.grow(alpha, 0, 1, "N", "H₃⁺")
    end = f.grow(alpha, W, -H)
    f.grow(end, 0, -1, "O", order=2)
    f.grow(end, W, H, "O", "⁻")
    return f


def _releasing_peptide() -> Formula:
    f = Formula()
    first = f.ring(-0.851, 0, 5, 0, swaps={4: ("N", "H")})
    f.grow(first[3], -0.809, -0.588, "O", order=2)
    join = f.grow(first[0], W, H)
    f.grow(join, 0, 1, "O", order=2)
    alpha = f.grow(f.grow(join, W, -H, "N", "H"), W, H)
    side = f.grow(alpha, 0, 1)
    third = f.ring(3 * W + 0.557, 3.262, 5, 252.5, doubles=(0, 3), swaps={2: ("N", "H"), 4: ("N", "")})
    f.bond(side, third[0])
    join = f.grow(alpha, W, -H)
    f.grow(join, 0, -1, "O", order=2)
    last = f.ring(5 * W + 0.737, 0.5 + 0.4255, 5, 210, swaps={0: ("N", "")})
    f.bond(join, last[0])
    end = f.grow(last[1], 0.208, -0.978)
    f.grow(end, -W, -H, "O", order=2)
    f.grow(end, W, -H, "N", "H₂")
    return f


FORMULAS = {"steroid": _testosterone(), "iodine": _thyroxine(), "amino": _glutamate(), "peptide": _releasing_peptide()}
FORMULA_PANELS = balanced("messenger_formulas", tuple(FORMULAS))
