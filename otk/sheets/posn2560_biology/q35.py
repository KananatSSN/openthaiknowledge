"""Q35: what is right about the life cycle of a flowering plant? Meiosis comes before
fertilisation (ก).

Paper problem: ข, "mitosis produces the gametes", is also true of plants, because the
haploid gametophyte makes them by mitosis. ก is recorded as the intended answer. The
generator asks for a numbered step of the cycle, so only one answer is possible."""

STEP = {"meiosis": "meiosis", "spore divides": "growth", "gametes by mitosis": "gametes",
        "doubles": "fertilisation"}
# step: (sets of chromosomes before, after, what it makes)
CHANGE = {"meiosis": (2, 1, "spores"), "growth": (1, 1, "gametophyte"),
          "gametes": (1, 1, "gametes"), "fertilisation": (1, 2, "zygote")}


def solve(case="meiosis", parts=("meiosis", "growth", "gametes", "fertilisation")):
    return parts.index(STEP[case]) + 1


def check(case="meiosis", parts=("meiosis", "growth", "gametes", "fertilisation")):
    """Follow the sets of chromosomes round the cycle."""
    wanted = {"meiosis": lambda a, b, made: a == 2 * b, "doubles": lambda a, b, made: b == 2 * a,
              "spore divides": lambda a, b, made: a == b and made == "gametophyte",
              "gametes by mitosis": lambda a, b, made: a == b and made == "gametes"}[case]
    found = [i + 1 for i, part in enumerate(parts) if wanted(*CHANGE[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "meiosis", "parts": ("meiosis", "growth", "gametes", "fertilisation")}
VARIANTS = [{"case": c, "parts": ("fertilisation", "meiosis", "growth", "gametes")}
            for c in STEP if c != "meiosis"]
ANSWER = solve(**PARAMS)
