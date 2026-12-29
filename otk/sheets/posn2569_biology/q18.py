"""Q18: in which human stage does the number of chromosomes differ from the others? Anaphase of mitosis (ข):
the sister chromatids have parted, so the cell holds 92. Metaphase, anaphase I and anaphase II all have 46."""

PICTURE = {"92 in all": "anaphase", "one row of doubles": "metaphase", "partners part": "anaphase1",
           "46 single": "anaphase2"}


def count(stage, diploid=46):
    """(chromosomes, chromatids) in the whole cell, counted by following the centromeres."""
    cell = [(pair, parent, 2) for pair in range(diploid // 2) for parent in "MP"]  # doubled in S phase
    if stage in ("metaphase", "anaphase1"):
        pass                                          # sisters still joined, one cell
    if stage == "anaphase2":
        cell = [c for c in cell if c[1] == "M"]       # half went to the other cell in meiosis I
    if stage in ("anaphase", "anaphase2"):
        cell = [(pair, parent, 1) for pair, parent, _ in cell for _ in range(2)]
    return len(cell), sum(c[2] for c in cell)


def solve(case="92 in all", parts=("metaphase", "anaphase", "anaphase1", "anaphase2")):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case="92 in all", parts=("metaphase", "anaphase", "anaphase1", "anaphase2")):
    wanted = {"92 in all": lambda s: count(s) == (92, 92), "46 single": lambda s: count(s) == (46, 46),
              "one row of doubles": lambda s: count(s) == (46, 92) and s != "anaphase1",
              "partners part": lambda s: count(s) == (46, 92) and s != "metaphase"}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(part)]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "92 in all", "parts": ("metaphase", "anaphase", "anaphase1", "anaphase2")}
VARIANTS = [{"case": c, "parts": ("anaphase1", "metaphase", "anaphase2", "anaphase")}
            for c in PICTURE if c != "92 in all"]
ANSWER = solve(**PARAMS)
