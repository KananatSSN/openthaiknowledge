"""Q61: which processes control how much urine is made and what is in it? Filtration and
reabsorption (ก).

Paper problem: the third process is printed as "excretion", which is only the result. If
secretion was meant, all three count and the answer is ง. ก is recorded for the words as
printed. The generator numbers all four on a plate and asks for one."""

STEP = {"leaves the knot": "filtration",
        "glucose returns": "reabsorption",
        "hydrogen ions added": "secretion",
        "leaves the body": "excretion"}
# step: (from, to, does the wall's cells' own transport decide it?)
FACTS = {"filtration": ("blood", "tubule", False), "reabsorption": ("tubule", "blood", True),
         "secretion": ("blood", "tubule", True), "excretion": ("tubule", "outside", False)}


def solve(case="leaves the knot", parts=("filtration", "reabsorption", "secretion", "excretion")):
    return parts.index(STEP[case]) + 1


def check(case="leaves the knot", parts=("filtration", "reabsorption", "secretion", "excretion")):
    wanted = {"leaves the knot": lambda f: f[:2] == ("blood", "tubule") and not f[2],
              "glucose returns": lambda f: f[1] == "blood",
              "hydrogen ions added": lambda f: f[:2] == ("blood", "tubule") and f[2],
              "leaves the body": lambda f: f[1] == "outside"}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "leaves the knot", "parts": ("filtration", "reabsorption", "secretion", "excretion")}
VARIANTS = [{"case": c, "parts": ("secretion", "filtration", "excretion", "reabsorption")}
            for c in STEP if c != "leaves the knot"]
ANSWER = solve(**PARAMS)
