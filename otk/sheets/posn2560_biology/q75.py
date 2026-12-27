"""Q75: which cell is not found in the phloem of a flowering plant? The vessel member (ค),
part of the xylem."""

CELL = {"not in phloem": "vessel",
        "carries sugar": "sieve_tube",
        "loads sugar": "companion",
        "stores starch": "parenchyma"}
# cell: (tissue, nucleus when mature?, alive when mature?, stores starch?)
FACTS = {"sieve_tube": ("phloem", False, True, False), "companion": ("phloem", True, True, False),
         "parenchyma": ("phloem", True, True, True), "vessel": ("xylem", False, False, False)}


def solve(case="not in phloem", parts=("sieve_tube", "companion", "parenchyma", "vessel")):
    return parts.index(CELL[case]) + 1


def check(case="not in phloem", parts=("sieve_tube", "companion", "parenchyma", "vessel")):
    wanted = {"not in phloem": lambda f: f[0] != "phloem",
              "carries sugar": lambda f: f[2] and not f[1],
              "loads sugar": lambda f: f[1] and not f[3],
              "stores starch": lambda f: f[3]}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "not in phloem", "parts": ("sieve_tube", "companion", "parenchyma", "vessel")}
VARIANTS = [{"case": c, "parts": ("parenchyma", "sieve_tube", "vessel", "companion")}
            for c in CELL if c != "not in phloem"]
ANSWER = solve(**PARAMS)
