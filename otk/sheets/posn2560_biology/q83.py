"""Q83: which plant loses water fastest? A tall tree on a cliff on a windy day (ง). Moss by a
waterfall and grass just after rain stand in damp air, and an orchid opens its pores at night.

The generator numbers four curves of water loss through a day and asks for one."""

from otk.sets._support.transport_diagrams import WATER_LOSS, water_loss

PLANT = {"windy and sunny": "windy_tree",
         "damp and cloudy": "humid_tree",
         "short of water": "dry_tree",
         "opens at night": "cam_orchid"}
# plant: water loss at 3:00, 10:00 and 13:00, read from the curves
FACTS = {plant: tuple(water_loss(plant, hour) for hour in (3, 10, 13)) for plant in WATER_LOSS}


def solve(case="windy and sunny", parts=("windy_tree", "humid_tree", "dry_tree", "cam_orchid")):
    return parts.index(PLANT[case]) + 1


def check(case="windy and sunny", parts=("windy_tree", "humid_tree", "dry_tree", "cam_orchid")):
    wanted = {"windy and sunny": lambda f: f[2] > 8,
              "damp and cloudy": lambda f: f[0] < f[1] < 3,
              "short of water": lambda f: f[1] > 1.3 * f[2] and f[1] > 3,
              "opens at night": lambda f: f[0] > f[2]}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "windy and sunny", "parts": ("windy_tree", "humid_tree", "dry_tree", "cam_orchid")}
VARIANTS = [{"case": c, "parts": ("dry_tree", "windy_tree", "cam_orchid", "humid_tree")}
            for c in PLANT if c != "windy and sunny"]
ANSWER = solve(**PARAMS)
