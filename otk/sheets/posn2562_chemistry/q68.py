"""A=N, D=O, E=Cl from the configurations: N-O cations (NO+, NO2+) and O-Cl anions."""

import re

CONFIGS = {"A": "1s2 2s2 2p3", "D": "1s2 2s2 2p4", "E": "1s2 2s2 2p6 3s2 3p5"}
SYMBOLS = {7: "N", 8: "O", 17: "Cl"}
ALL_ANIONS = ("ClO-", "ClO2-", "ClO3-", "ClO4-")


def _with_anions(anions):
    """Correct option first; each wrong one fails in a different way."""
    others = tuple(a for a in ALL_ANIONS if a not in anions)
    return (
        ("NO+", "NO2+", *anions),                  # correct
        ("NO2-", "NO3-", *others),                 # anions offered for the cation part
        ("NO+", "NO3-", anions[0], others[0]),     # an anion mixed into the cations
        ("NH4+", "H3O+", "Cl-", "O2-"),            # other elements; one-element anions
    )


def solve(order=(0, 1, 2, 3), anions=("ClO-", "ClO3-")):
    return order.index(0)


def _elements(formula):
    return {m for m in re.findall(r"[A-Z][a-z]?", formula)}


def check(order=(0, 1, 2, 3), anions=("ClO-", "ClO3-")):
    # Identify the elements from electron counts, then test every offered ion.
    z = {k: sum(int(n) for n in re.findall(r"[spdf](\d+)", v)) for k, v in CONFIGS.items()}
    a, d, e = (SYMBOLS[z[k]] for k in "ADE")
    choices = _with_anions(anions)

    def fits(choice):
        cations, anions_ = choice[:2], choice[2:]
        return (all(_elements(f) == {a, d} and f.endswith("+") for f in cations)
                and all(_elements(f) == {d, e} and f.endswith("-") for f in anions_))

    valid = [i for i, c in enumerate(choices) if fits(c)]
    assert len(valid) == 1
    return order.index(valid[0])


PARAMS = {"order": (0, 1, 2, 3), "anions": ("ClO-", "ClO3-")}
VARIANTS = [
    {"order": (1, 0, 2, 3), "anions": ("ClO2-", "ClO4-")},
    {"order": (2, 3, 0, 1), "anions": ("ClO-", "ClO4-")},
    {"order": (3, 1, 2, 0), "anions": ("ClO3-", "ClO4-")},
]

ANSWER = solve(**PARAMS)
