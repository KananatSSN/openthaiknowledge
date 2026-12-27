"""Q42: how does a transmitter change the dendrite's potential? It may depolarise or
hyperpolarise it (ง), depending on which ions its receptor lets through.

The generator shows the ion and asks for the change."""

CHARGE = {"Na⁺": 1, "K⁺": 1, "Cl⁻": -1, "Ca²⁺": 2}
WAY = {"Na⁺": "in", "K⁺": "out", "Cl⁻": "in", "Ca²⁺": "in"}
# Potential at which each ion would stop flowing, mV.
BALANCE = {"Na⁺": 60, "K⁺": -90, "Cl⁻": -80, "Ca²⁺": 120}


def solve(ion="Na⁺"):
    """(name of the change, does the inside become less or more negative?)"""
    gain = CHARGE[ion] * (1 if WAY[ion] == "in" else -1)
    return ("depolarization", "less") if gain > 0 else ("hyperpolarization", "more")


def check(ion="Na⁺", rest=-70):
    """An open channel pulls the potential towards the ion's balance point."""
    after = rest + 0.1 * (BALANCE[ion] - rest)
    return (("depolarization" if after > rest else "hyperpolarization"),
            ("less" if abs(after) < abs(rest) else "more"))


PARAMS = {"ion": "Na⁺"}
VARIANTS = [{"ion": "K⁺"}, {"ion": "Cl⁻"}, {"ion": "Ca²⁺"}]
ANSWER = solve(**PARAMS)
