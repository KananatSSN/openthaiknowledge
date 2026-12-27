"""Q100: which ecological pyramid may be upside down? The pyramid of biomass in fresh water (ง).
Tiny algae are eaten almost as fast as they grow, so few are present at any moment.

An energy pyramid never is; rice plants outnumber their eaters; a forest's trees outweigh theirs."""

from otk.sets._support.ecology_diagrams import PYRAMIDS

PYRAMID = {"mass in water": "plankton_mass",
           "one tree": "tree_numbers",
           "energy": "energy",
           "rice field": "rice_numbers"}
# pyramid: (unit, producers at least as many as the next level?)
FACTS = {name: (unit, amounts[0] >= amounts[1]) for name, (unit, amounts) in PYRAMIDS.items()}


def solve(case="mass in water", parts=("rice_numbers", "tree_numbers", "plankton_mass", "energy")):
    return "ABCD"[parts.index(PYRAMID[case])]


def check(case="mass in water", parts=("rice_numbers", "tree_numbers", "plankton_mass", "energy")):
    wanted = {"mass in water": lambda f: f == ("g/m²", False),
              "one tree": lambda f: f == ("number", False),
              "energy": lambda f: "kJ" in f[0],
              "rice field": lambda f: f == ("number", True)}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "mass in water", "parts": ("rice_numbers", "tree_numbers", "plankton_mass", "energy")}
VARIANTS = [{"case": c, "parts": ("plankton_mass", "rice_numbers", "energy", "tree_numbers")}
            for c in PYRAMID if c != "mass in water"]
ANSWER = solve(**PARAMS)
