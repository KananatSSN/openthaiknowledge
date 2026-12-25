"""Q13: how do oestrogen and testosterone differ? In their functional groups (ข);
both have the four fused rings of a steroid and neither has fatty acids.

The generator asks which of four drawn steroids is the named hormone."""

from otk.sets._support.process_diagrams import steroid_bonds

# (carbon, hydrogen, oxygen)
FORMULA = {"testosterone": (19, 28, 2), "estradiol": (18, 24, 2),
           "progesterone": (21, 30, 2), "cholesterol": (27, 46, 1)}


def formula(name):
    """Count the atoms of the drawn skeleton, filling every carbon up to four bonds."""
    used = {}
    for a, b, order in steroid_bonds(name):
        for atom in (a, b):
            used[atom] = used.get(atom, 0) + order
    oxygens = [atom for atom in used if isinstance(atom, str)]
    hydrogens = sum((2 if atom in oxygens else 4) - bonds for atom, bonds in used.items())
    return len(used) - len(oxygens), hydrogens, len(oxygens)


def rings(name):
    """Independent cycles of the skeleton: bonds - atoms + 1."""
    bonds = steroid_bonds(name)
    return len(bonds) - len({atom for bond in bonds for atom in bond[:2]}) + 1


def solve(name="testosterone", parts=("testosterone", "estradiol", "progesterone", "cholesterol")):
    return "ABCD"[parts.index(name)]


def check(name="testosterone", parts=("testosterone", "estradiol", "progesterone", "cholesterol")):
    found = [x for x, part in zip("ABCD", parts) if formula(part) == FORMULA[name]]
    return found[0] if len(found) == 1 else None


PARAMS = {"name": "testosterone",
          "parts": ("testosterone", "estradiol", "progesterone", "cholesterol")}
VARIANTS = [{"name": "estradiol", "parts": ("cholesterol", "progesterone", "estradiol", "testosterone")},
            {"name": "testosterone", "parts": ("estradiol", "progesterone", "cholesterol", "testosterone")},
            {"name": "estradiol", "parts": ("estradiol", "testosterone", "cholesterol", "progesterone")}]
ANSWER = solve(**PARAMS)
