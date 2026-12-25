"""Q101: what mainly gives each biome on land its character? The average rainfall and
temperature (ค). Height and sunlight act through these two, and the living things follow."""

from otk.sets._support.environment_diagrams import CLIMATES

CLIMATE = {"always hot and wet": "rainforest",
           "dry all year": "desert",
           "frozen most of the year": "tundra",
           "cold winter, steady rain": "deciduous"}
# climate: (coldest month, warmest month, rain in a year)
FACTS = {name: (min(warmth), max(warmth), sum(rain)) for name, (warmth, rain) in CLIMATES.items()}


def solve(case="always hot and wet", parts=("rainforest", "desert", "tundra", "deciduous")):
    return "ABCD"[parts.index(CLIMATE[case])]


def check(case="always hot and wet", parts=("rainforest", "desert", "tundra", "deciduous")):
    wanted = {"always hot and wet": lambda f: f[0] > 18 and f[2] > 2000,
              "dry all year": lambda f: f[0] > 0 and f[2] < 250,
              "frozen most of the year": lambda f: f[1] < 10,
              "cold winter, steady rain": lambda f: f[0] < 5 and f[1] > 20}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "always hot and wet", "parts": ("rainforest", "desert", "tundra", "deciduous")}
VARIANTS = [{"case": c, "parts": ("tundra", "rainforest", "deciduous", "desert")}
            for c in CLIMATE if c != "always hot and wet"]
ANSWER = solve(**PARAMS)
