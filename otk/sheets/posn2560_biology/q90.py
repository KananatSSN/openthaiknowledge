"""Q90: which cells in the testis may have no Y chromosome? Spermatids and secondary spermatocytes
(ก). X and Y part in meiosis I, so half of the cells after it carry only X."""

from otk.sets._support.reproduction_diagrams import SPERM_CELLS

CELL = {"secondary, no Y": "secondary_x",
        "spermatid, no Y": "spermatid_x",
        "spermatid with Y": "spermatid_y",
        "before meiosis I": "primary"}
# cell: (has Y?, chromosomes, chromatids in each)
FACTS = {cell: ("Y" in dict(found), len(found), found[0][1]) for cell, found in SPERM_CELLS.items()}


def solve(case="secondary, no Y", parts=("primary", "secondary_x", "spermatid_x", "spermatid_y")):
    return "ABCD"[parts.index(CELL[case])]


def check(case="secondary, no Y", parts=("primary", "secondary_x", "spermatid_x", "spermatid_y")):
    wanted = {"secondary, no Y": lambda f: f == (False, 2, 2),
              "spermatid, no Y": lambda f: f == (False, 2, 1),
              "spermatid with Y": lambda f: f == (True, 2, 1),
              "before meiosis I": lambda f: f[1] == 4}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "secondary, no Y", "parts": ("primary", "secondary_x", "spermatid_x", "spermatid_y")}
VARIANTS = [{"case": c, "parts": ("spermatid_x", "primary", "spermatid_y", "secondary_x")}
            for c in CELL if c != "secondary, no Y"]
ANSWER = solve(**PARAMS)
