"""Q25: what takes part in carrying carbon dioxide? Interstitial fluid, red cells,
haemoglobin and plasma (ก); white cells and platelets do not.

The generator numbers four steps on a plate and asks which one a fact fits."""

STEP = {"most": "bicarbonate", "least": "dissolved", "protein": "carbamino", "enzyme": "enzyme"}
# Rough share of the CO2 carried in each form; the enzyme step is not a form.
SHARE = {"dissolved": 7, "carbamino": 23, "bicarbonate": 70}


def solve(fact="most", parts=("dissolved", "carbamino", "enzyme", "bicarbonate")):
    return parts.index(STEP[fact]) + 1


def check(fact="most", parts=("dissolved", "carbamino", "enzyme", "bicarbonate")):
    if fact in ("most", "least"):
        step = (max if fact == "most" else min)(SHARE, key=SHARE.get)
    elif fact == "protein":         # the form that is neither free gas nor an ion
        step = (set(SHARE) - {"dissolved", "bicarbonate"}).pop()
    else:                           # the one numbered step that carries nothing
        step = (set(parts) - set(SHARE)).pop()
    return parts.index(step) + 1


PARAMS = {"fact": "most", "parts": ("dissolved", "carbamino", "enzyme", "bicarbonate")}
VARIANTS = [{"fact": "least", "parts": ("enzyme", "bicarbonate", "dissolved", "carbamino")},
            {"fact": "protein", "parts": ("bicarbonate", "enzyme", "carbamino", "dissolved")},
            {"fact": "enzyme", "parts": ("carbamino", "dissolved", "bicarbonate", "enzyme")}]
ANSWER = solve(**PARAMS)
