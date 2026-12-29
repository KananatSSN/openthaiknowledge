"""Q117: fewer kinds of herb does not mean the ecosystem has lost its balance completely, so ก is wrong. Soil, seeds and roots
remain after the fire, so what follows is secondary succession."""

PICTURE = {
    'secondary': 'burnt_soil',
    'primary': 'new_lava',
    'fuel': 'packed_fuel',
    'light': 'open_forest',
}
# place: (soil left?, burnt or bare now?, fuel on the ground)
FACTS = {
    'burnt_soil': (True, True, 'none'),
    'new_lava': (False, True, 'none'),
    'packed_fuel': (True, False, 'much'),
    'open_forest': (True, False, 'little'),
}
WANTED = {
    'secondary': lambda f: f[0] and f[1],
    'primary': lambda f: not f[0],
    'fuel': lambda f: f[2] == "much",
    'light': lambda f: f[2] == "little",
}


def solve(case='secondary', parts=('burnt_soil', 'new_lava', 'packed_fuel', 'open_forest')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='secondary', parts=('burnt_soil', 'new_lava', 'packed_fuel', 'open_forest')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'secondary', "parts": ('burnt_soil', 'new_lava', 'packed_fuel', 'open_forest')}
VARIANTS = [{"case": c, "parts": ('packed_fuel', 'burnt_soil', 'open_forest', 'new_lava')} for c in PICTURE if c != 'secondary']
ANSWER = solve(**PARAMS)
