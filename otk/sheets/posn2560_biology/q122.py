"""Q122: which hormone's target is not an endocrine gland? MSH (ข), which acts on the pigment cells
of the skin. TSH, ACTH and FSH act on the thyroid, the adrenal cortex and the gonads."""

TARGET = {"not a gland": "skin",
          "TSH": "thyroid",
          "ACTH": "adrenal_cortex",
          "FSH": "ovary"}
# target: what it secretes into the blood when the pituitary's hormone arrives
FACTS = {"thyroid": "thyroxine", "adrenal_cortex": "cortisol", "ovary": "oestrogen", "skin": None}


def solve(case="not a gland", parts=("thyroid", "adrenal_cortex", "ovary", "skin")):
    return parts.index(TARGET[case]) + 1


def check(case="not a gland", parts=("thyroid", "adrenal_cortex", "ovary", "skin")):
    wanted = {"not a gland": lambda f: f is None,
              "TSH": lambda f: f == "thyroxine",
              "ACTH": lambda f: f == "cortisol",
              "FSH": lambda f: f == "oestrogen"}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "not a gland", "parts": ("thyroid", "adrenal_cortex", "ovary", "skin")}
VARIANTS = [{"case": c, "parts": ("ovary", "thyroid", "skin", "adrenal_cortex")}
            for c in TARGET if c != "not a gland"]
ANSWER = solve(**PARAMS)
