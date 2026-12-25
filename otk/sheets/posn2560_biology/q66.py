"""Q66: which statement about the structure of DNA is wrong? None (ง): it is a double helix
of nucleotides, each a sugar, a phosphate and a base, joined by phosphodiester bonds.

The generator numbers four parts of a flattened helix and asks for one."""

PART = {"holds phosphorus": "phosphate",
        "differs from RNA": "sugar",
        "carries the code": "base",
        "melts apart": "hydrogen_bond"}
# part: (elements, same in every nucleotide?, inside one strand?)
FACTS = {"phosphate": ("PO", True, True), "sugar": ("CHO", True, True), "base": ("CHNO", False, True),
         "hydrogen_bond": ("", True, False)}


def solve(case="carries the code", parts=("phosphate", "sugar", "base", "hydrogen_bond")):
    return parts.index(PART[case]) + 1


def check(case="carries the code", parts=("phosphate", "sugar", "base", "hydrogen_bond")):
    wanted = {"holds phosphorus": lambda f: "P" in f[0],
              "differs from RNA": lambda f: f[0] == "CHO",
              "carries the code": lambda f: not f[1],
              "melts apart": lambda f: not f[2]}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "carries the code", "parts": ("phosphate", "sugar", "base", "hydrogen_bond")}
VARIANTS = [{"case": c, "parts": ("base", "phosphate", "hydrogen_bond", "sugar")}
            for c in PART if c != "carries the code"]
ANSWER = solve(**PARAMS)
