"""Q120: 26-29 °C all year, over 2,000 mm of rain and evergreen trees in layers make a tropical rain forest (ข)."""

PICTURE = {
    'rain': 'rain_forest',
    'savanna': 'savanna',
    'leaves': 'leaf_fall',
    'grass': 'grassland',
}
# biome: (mean temperature, °C; rain in a year, mm)
FACTS = {
    'rain_forest': (27, 2600),
    'savanna': (25, 900),
    'leaf_fall': (11, 1000),
    'grassland': (9, 500),
}
WANTED = {
    'rain': lambda f: 26 <= f[0] <= 29 and f[1] > 2000,
    'savanna': lambda f: f[0] > 20 and f[1] < 2000,
    'leaves': lambda f: f[0] < 20 and f[1] >= 750,
    'grass': lambda f: f[0] < 20 and f[1] < 750,
}


def solve(case='rain', parts=('rain_forest', 'savanna', 'leaf_fall', 'grassland')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rain', parts=('rain_forest', 'savanna', 'leaf_fall', 'grassland')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which printed biome fits 26-29 °C and more than 2,000 mm of rain?"""
    options = {"ก": "grassland", "ข": "rain_forest", "ค": "leaf_fall", "ง": "savanna"}
    return [option for option, biome in options.items() if 26 <= FACTS[biome][0] <= 29 and FACTS[biome][1] > 2000]


PARAMS = {"case": 'rain', "parts": ('rain_forest', 'savanna', 'leaf_fall', 'grassland')}
VARIANTS = [{"case": c, "parts": ('leaf_fall', 'rain_forest', 'grassland', 'savanna')} for c in PICTURE if c != 'rain']
ANSWER = solve(**PARAMS)
