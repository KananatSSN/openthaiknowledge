"""Q117: which statement about mutation is wrong? That it cannot happen naturally (ง). Copying
errors happen without any radiation or chemicals.

The generator asks for the four changes to whole stretches of a chromosome."""

from otk.sets._support.evolution_diagrams import CHROMOSOME_CHANGES

CHANGE = {"stretch lost": "deletion",
          "stretch repeated": "duplication",
          "stretch turned round": "inversion",
          "swapped with another": "translocation"}
# change: (chromosomes involved, stretches before, stretches after)
FACTS = {name: (len(before), sorted("".join(before)), sorted("".join(after)))
         for name, (before, after) in CHROMOSOME_CHANGES.items()}


def solve(case="stretch lost", parts=("deletion", "duplication", "inversion", "translocation")):
    return "ABCD"[parts.index(CHANGE[case])]


def check(case="stretch lost", parts=("deletion", "duplication", "inversion", "translocation")):
    wanted = {"stretch lost": lambda f: len(f[2]) < len(f[1]),
              "stretch repeated": lambda f: len(f[2]) > len(f[1]),
              "stretch turned round": lambda f: f[0] == 1 and f[1] == f[2],
              "swapped with another": lambda f: f[0] == 2 and f[1] == f[2]}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "stretch lost", "parts": ("deletion", "duplication", "inversion", "translocation")}
VARIANTS = [{"case": c, "parts": ("inversion", "deletion", "translocation", "duplication")}
            for c in CHANGE if c != "stretch lost"]
ANSWER = solve(**PARAMS)
