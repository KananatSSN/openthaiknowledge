"""Q85: a piece of potato stands in distilled water for two hours. What happens to its mass? It
goes up, as water moves into the cells (ข).

The generator shows four strips of 5.00 g after two hours in different sucrose solutions."""

from otk.sets._support.transport_diagrams import POTATO_BATHS, potato_mass

BATH = {"distilled": "water",
        "0.2 M": "weak",
        "0.4 M": "medium",
        "0.6 M": "strong"}
# bath: grams after two hours, as the balance shows
FACTS = {bath: potato_mass(bath) for bath in POTATO_BATHS}


def solve(case="distilled", parts=("water", "weak", "medium", "strong")):
    return "ABCD"[parts.index(BATH[case])]


def check(case="distilled", parts=("water", "weak", "medium", "strong")):
    wanted = {"distilled": lambda f: f == max(FACTS.values()),
              "0.2 M": lambda f: 5 < f < max(FACTS.values()),
              "0.4 M": lambda f: min(FACTS.values()) < f < 5,
              "0.6 M": lambda f: f == min(FACTS.values())}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "distilled", "parts": ("water", "weak", "medium", "strong")}
VARIANTS = [{"case": c, "parts": ("medium", "water", "strong", "weak")}
            for c in BATH if c != "distilled"]
ANSWER = solve(**PARAMS)
