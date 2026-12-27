"""Q28: what is needed to turn fibrinogen into fibrin? Thrombin (ค). Platelets,
vitamin K and prothrombin all act earlier.

The generator numbers the four proteins of the pathway."""

ROLE = {"makes fibrin": "thrombin", "needs vitamin k": "prothrombin",
        "soluble in plasma, becomes threads": "fibrinogen", "net": "fibrin"}
# product: (made from, enzyme)
STEPS = {"thrombin": ("prothrombin", "thromboplastin"), "fibrin": ("fibrinogen", "thrombin")}


def solve(role="makes fibrin", parts=("prothrombin", "thrombin", "fibrinogen", "fibrin")):
    return parts.index(ROLE[role]) + 1


def check(role="makes fibrin", parts=("prothrombin", "thrombin", "fibrinogen", "fibrin")):
    """Trace back from the net, which is the only product that acts on nothing further."""
    enzymes = {enzyme for _, enzyme in STEPS.values()}
    net = next(product for product in STEPS if product not in enzymes)
    threads, enzyme = STEPS[net]
    found = {"net": net, "soluble in plasma, becomes threads": threads, "makes fibrin": enzyme,
             "needs vitamin k": STEPS[enzyme][0]}[role]
    return parts.index(found) + 1


PARAMS = {"role": "makes fibrin", "parts": ("prothrombin", "thrombin", "fibrinogen", "fibrin")}
VARIANTS = [{"role": r, "parts": ("fibrin", "prothrombin", "thrombin", "fibrinogen")}
            for r in ROLE if r != "makes fibrin"]
ANSWER = solve(**PARAMS)
