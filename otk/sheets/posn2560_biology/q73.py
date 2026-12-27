"""Q73: which cell does least to strengthen a plant? Parenchyma (ค), with its thin wall."""

PART = {"least strength": "pith",
        "stretches with growth": "collenchyma",
        "rigid cap": "fiber",
        "water and support": "vessel"}
# part: (thick wall?, lignin?, carries water?)
FACTS = {"collenchyma": (True, False, False), "fiber": (True, True, False), "vessel": (True, True, True),
         "pith": (False, False, False)}


def solve(case="least strength", parts=("collenchyma", "fiber", "vessel", "pith")):
    return parts.index(PART[case]) + 1


def check(case="least strength", parts=("collenchyma", "fiber", "vessel", "pith")):
    wanted = {"least strength": lambda f: not f[0],
              "stretches with growth": lambda f: f[0] and not f[1],
              "rigid cap": lambda f: f[1] and not f[2],
              "water and support": lambda f: f[2]}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "least strength", "parts": ("collenchyma", "fiber", "vessel", "pith")}
VARIANTS = [{"case": c, "parts": ("vessel", "collenchyma", "pith", "fiber")}
            for c in PART if c != "least strength"]
ANSWER = solve(**PARAMS)
