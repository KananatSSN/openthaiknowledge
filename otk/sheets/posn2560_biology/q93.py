"""Q93: which organ comes from the same germ layer as the kidneys? The notochord (ก), from the
mesoderm. The lungs' and pancreas's linings are endoderm and the brain is ectoderm."""

PART = {"same layer as kidney": "notochord",
        "becomes kidney": "kidney_tissue",
        "becomes brain": "neural_tube",
        "lines lungs and pancreas": "gut"}
# part: (germ layer, on the midline?)
FACTS = {"neural_tube": ("ectoderm", True), "notochord": ("mesoderm", True), "kidney_tissue": ("mesoderm", False),
         "gut": ("endoderm", True)}


def solve(case="same layer as kidney", parts=("neural_tube", "notochord", "kidney_tissue", "gut")):
    return parts.index(PART[case]) + 1


def check(case="same layer as kidney", parts=("neural_tube", "notochord", "kidney_tissue", "gut")):
    wanted = {"same layer as kidney": lambda f: f == ("mesoderm", True),
              "becomes kidney": lambda f: f == ("mesoderm", False),
              "becomes brain": lambda f: f[0] == "ectoderm",
              "lines lungs and pancreas": lambda f: f[0] == "endoderm"}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "same layer as kidney", "parts": ("neural_tube", "notochord", "kidney_tissue", "gut")}
VARIANTS = [{"case": c, "parts": ("kidney_tissue", "neural_tube", "gut", "notochord")}
            for c in PART if c != "same layer as kidney"]
ANSWER = solve(**PARAMS)
