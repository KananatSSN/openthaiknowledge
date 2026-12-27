"""Q124: what causes Cushing's syndrome? Too much glucocorticoid (ค). The extra cortisol may come
from the adrenal cortex itself, which then switches ACTH off, or from too much ACTH."""

from otk.sets._support.hormone_diagrams import CORTISOL_CASES

CASE = {"Cushing, adrenal": "adrenal_tumour",
        "Cushing, pituitary": "pituitary_tumour",
        "adrenal failure": "adrenal_failure",
        "healthy": "healthy"}
# case: (ACTH, cortisol) against normal: 1 is high, 0 normal, -1 low
FACTS = {name: tuple((level > 1.5) - (level < 0.5) for level in levels) for name, levels in CORTISOL_CASES.items()}


def solve(case="Cushing, adrenal", parts=("healthy", "pituitary_tumour", "adrenal_tumour", "adrenal_failure")):
    return "ABCD"[parts.index(CASE[case])]


def check(case="Cushing, adrenal", parts=("healthy", "pituitary_tumour", "adrenal_tumour", "adrenal_failure")):
    wanted = {"Cushing, adrenal": lambda f: f == (-1, 1),
              "Cushing, pituitary": lambda f: f == (1, 1),
              "adrenal failure": lambda f: f == (1, -1),
              "healthy": lambda f: f == (0, 0)}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "Cushing, adrenal", "parts": ("healthy", "pituitary_tumour", "adrenal_tumour", "adrenal_failure")}
VARIANTS = [{"case": c, "parts": ("adrenal_tumour", "healthy", "adrenal_failure", "pituitary_tumour")}
            for c in CASE if c != "Cushing, adrenal"]
ANSWER = solve(**PARAMS)
