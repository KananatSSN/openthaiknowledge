"""Q20: which statement about Klinefelter (47,XXY) and Jacob (47,XYY) men is false? That both come only from
an abnormal sperm (ข): XXY can also come from an egg with two X. ค is true: only a father has a Y, and two Y
come from his anaphase II. ง is true: a man with one X shows a recessive allele that a second X could hide."""

GAMETES = {"egg_two_x": ("XX", "Y"), "sperm_xy": ("X", "XY"), "sperm_two_y": ("X", "YY"), "sperm_none": ("X", "")}
PICTURE = {"XXY from the mother": "egg_two_x", "XXY from the father": "sperm_xy", "XYY": "sperm_two_y",
           "X0": "sperm_none"}


def solve(case="XXY from the mother", parts=("egg_two_x", "sperm_xy", "sperm_two_y", "sperm_none")):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case="XXY from the mother", parts=("egg_two_x", "sperm_xy", "sperm_two_y", "sperm_none")):
    """Join each egg and sperm, then see whose gamete had the wrong number."""
    wanted = {"XXY from the mother": ("XXY", "egg"), "XXY from the father": ("XXY", "sperm"),
              "XYY": ("XYY", "sperm"), "X0": ("X", "sperm")}[case]
    found = []
    for mark, part in zip("ABCD", parts):
        egg, sperm = GAMETES[part]
        wrong = [name for name, cell in (("egg", egg), ("sperm", sperm)) if len(cell) != 1]
        if ("".join(sorted(egg + sperm)), *wrong) == wanted:
            found.append(mark)
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "XXY from the mother", "parts": ("egg_two_x", "sperm_xy", "sperm_two_y", "sperm_none")}
VARIANTS = [{"case": c, "parts": ("sperm_two_y", "egg_two_x", "sperm_none", "sperm_xy")}
            for c in PICTURE if c != "XXY from the mother"]
ANSWER = solve(**PARAMS)
