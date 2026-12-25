"""Q88: a paramecium splits in two. Which dividing cell is most like it? Spermatogonia (ข), which
divide by mitosis into cells with the same chromosomes. Spermatocytes divide by meiosis and
spermatids do not divide."""

CELL = {"mitosis": "spermatogonium",
        "meiosis I": "primary",
        "meiosis II": "secondary",
        "no division": "spermatid"}
# cell: (chromosome sets, chromosome sets in each daughter cell, chromatids per chromosome before dividing)
FACTS = {"spermatogonium": (2, 2, 2), "primary": (2, 1, 2), "secondary": (1, 1, 2), "spermatid": (1, None, 1)}


def solve(case="mitosis", parts=("spermatogonium", "primary", "secondary", "spermatid")):
    return parts.index(CELL[case]) + 1


def check(case="mitosis", parts=("spermatogonium", "primary", "secondary", "spermatid")):
    wanted = {"mitosis": lambda f: f[:2] == (2, 2),
              "meiosis I": lambda f: f[:2] == (2, 1),
              "meiosis II": lambda f: f[:2] == (1, 1),
              "no division": lambda f: f[1] is None}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "mitosis", "parts": ("spermatogonium", "primary", "secondary", "spermatid")}
VARIANTS = [{"case": c, "parts": ("secondary", "spermatogonium", "spermatid", "primary")}
            for c in CELL if c != "mitosis"]
ANSWER = solve(**PARAMS)
