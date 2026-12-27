"""Q98: in logistic growth, what happens as a population nears the carrying capacity? Its growth
slows down (ข)."""

from otk.sets._support.ecology_diagrams import CAPACITY, GROWTH, GROWTH_POINTS, growth_rate, population

POINT = {"nearing K": "slowing",
         "steepest": "fastest",
         "few parents": "early",
         "at K": "level"}
# point: (share of the carrying capacity, growth rate as a share of the greatest rate)
FACTS = {name: (population(time) / CAPACITY, growth_rate(time) / (GROWTH * CAPACITY / 4))
         for name, time in GROWTH_POINTS.items()}


def solve(case="nearing K", parts=("early", "fastest", "slowing", "level")):
    return parts.index(POINT[case]) + 1


def check(case="nearing K", parts=("early", "fastest", "slowing", "level")):
    wanted = {"nearing K": lambda f: 0.8 < f[0] < 0.97 and f[1] > 0.1,
              "steepest": lambda f: f[1] > 0.99,
              "few parents": lambda f: f[0] < 0.2,
              "at K": lambda f: f[0] > 0.99 and f[1] < 0.05}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "nearing K", "parts": ("early", "fastest", "slowing", "level")}
VARIANTS = [{"case": c, "parts": ("slowing", "early", "level", "fastest")}
            for c in POINT if c != "nearing K"]
ANSWER = solve(**PARAMS)
