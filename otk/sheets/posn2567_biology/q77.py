"""Q77: A temperate deciduous forest, B tundra, C tropical forest (ข)."""

PICTURE = {
    'cold': 'tundra',
    'dry': 'desert',
    'mild': 'temperate_forest',
    'wet': 'rainforest',
}
# biome: yearly mean temperature in degrees Celsius, yearly rain in centimetres
FACTS = {
    'tundra': (-8, 25),
    'desert': (22, 12),
    'temperate_forest': (11, 130),
    'rainforest': (26, 310),
}
WANTED = {
    'cold': lambda f: f[0] < 0,
    'dry': lambda f: f[0] > 15 and f[1] < 25,
    'mild': lambda f: 5 < f[0] < 15,
    'wet': lambda f: f[1] > 250,
}


def solve(case='cold', parts=('tundra', 'desert', 'temperate_forest', 'rainforest')):
    return parts.index(PICTURE[case]) + 1


def check(case='cold', parts=('tundra', 'desert', 'temperate_forest', 'rainforest')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'cold', "parts": ('tundra', 'desert', 'temperate_forest', 'rainforest')}
VARIANTS = [{"case": c, "parts": ('temperate_forest', 'tundra', 'rainforest', 'desert')} for c in PICTURE if c != 'cold']
ANSWER = solve(**PARAMS)
