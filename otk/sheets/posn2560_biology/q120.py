"""Q120: from R = 0.6 and r = 0.4, which frequencies can chance no longer change? R = 1 and r = 0
(ข). Once an allele is lost, drift has nothing left to act on. R = 0 and r = 1 would also be
an end point, but it is not offered."""

from otk.sets._support.evolution_diagrams import DRIFTS, drift

POPULATION = {"R fixed": "fixed",
              "R lost": "lost",
              "still drifting": "wandering",
              "large and steady": "steady"}
# population: (last frequency of R, widest swing)
FACTS = {name: (drift(name)[-1], max(drift(name)) - min(drift(name))) for name in DRIFTS}


def solve(case="R fixed", parts=("fixed", "lost", "wandering", "steady")):
    return "ABCD"[parts.index(POPULATION[case])]


def check(case="R fixed", parts=("fixed", "lost", "wandering", "steady")):
    wanted = {"R fixed": lambda f: f[0] == 1,
              "R lost": lambda f: f[0] == 0,
              "still drifting": lambda f: 0 < f[0] < 1 and f[1] > 0.3,
              "large and steady": lambda f: f[1] < 0.1}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "R fixed", "parts": ("fixed", "lost", "wandering", "steady")}
VARIANTS = [{"case": c, "parts": ("wandering", "fixed", "steady", "lost")}
            for c in POPULATION if c != "R fixed"]
ANSWER = solve(**PARAMS)
