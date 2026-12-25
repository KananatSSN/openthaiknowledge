"""Q74: which organ has a cortex? The stem (ก). A leaf has mesophyll instead, a fruit has a
pericarp, and a seed has a coat, food store and embryo."""

ORGAN = {"cortex": "stem",
         "mesophyll": "leaf",
         "pericarp": "fruit",
         "cotyledons": "seed"}
# organ: tissues or parts, from the outside in
FACTS = {"stem": ("epidermis", "cortex", "vascular bundles", "pith"),
         "leaf": ("epidermis", "palisade mesophyll", "spongy mesophyll", "epidermis"),
         "fruit": ("exocarp", "mesocarp", "endocarp", "seeds"), "seed": ("seed coat", "cotyledon", "embryo axis")}


def solve(case="cortex", parts=("stem", "leaf", "fruit", "seed")):
    return "ABCD"[parts.index(ORGAN[case])]


def check(case="cortex", parts=("stem", "leaf", "fruit", "seed")):
    wanted = {"cortex": lambda f: "cortex" in f,
              "mesophyll": lambda f: any("mesophyll" in t for t in f),
              "pericarp": lambda f: sum(t.endswith("carp") for t in f) == 3,
              "cotyledons": lambda f: "cotyledon" in f}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "cortex", "parts": ("stem", "leaf", "fruit", "seed")}
VARIANTS = [{"case": c, "parts": ("fruit", "stem", "seed", "leaf")}
            for c in ORGAN if c != "cortex"]
ANSWER = solve(**PARAMS)
