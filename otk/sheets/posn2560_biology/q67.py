"""Q67: which statement about replication is right? DNA polymerase joins the nucleotides (ข).
Helicase, not ligase, breaks the hydrogen bonds, and the leading strand grows without a break.

The generator numbers four enzymes at a fork and asks for one."""

ENZYME = {"unwinds": "helicase",
          "adds nucleotides": "polymerase",
          "lays RNA": "primase",
          "seals": "ligase"}
# enzyme: (what it makes or breaks, needs a free 3' end already there?)
FACTS = {"helicase": ("breaks hydrogen bonds", False), "polymerase": ("long DNA", True),
         "primase": ("short RNA", False), "ligase": ("one bond", True)}


def solve(case="adds nucleotides", parts=("helicase", "polymerase", "primase", "ligase")):
    return parts.index(ENZYME[case]) + 1


def check(case="adds nucleotides", parts=("helicase", "polymerase", "primase", "ligase")):
    wanted = {"unwinds": lambda f: "breaks" in f[0],
              "adds nucleotides": lambda f: f[1] and "DNA" in f[0],
              "lays RNA": lambda f: "RNA" in f[0],
              "seals": lambda f: f[0] == "one bond"}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "adds nucleotides", "parts": ("helicase", "polymerase", "primase", "ligase")}
VARIANTS = [{"case": c, "parts": ("primase", "helicase", "ligase", "polymerase")}
            for c in ENZYME if c != "adds nucleotides"]
ANSWER = solve(**PARAMS)
