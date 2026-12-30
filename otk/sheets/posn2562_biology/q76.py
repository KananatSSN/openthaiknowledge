"""Q76: the first settlers grow fast and breed early (ค)."""

PICTURE = {
    'crust': 'crust',
    'forest': 'forest',
    'grass': 'grass',
    'bush': 'bush',
}
# stage: what grows
FACTS = {
    'crust': 'lichens and mosses on bare rock',
    'grass': 'grasses and herbs on thin soil',
    'bush': 'shrubs shade out the grass',
    'forest': 'shade-bearing trees that stay',
}
WANTED = {
    'crust': lambda f: "bare" in f,
    'forest': lambda f: "stay" in f,
    'grass': lambda f: "herbs" in f,
    'bush': lambda f: "shrubs" in f,
}


def solve(case='crust', parts=('crust', 'grass', 'bush', 'forest')):
    return parts.index(PICTURE[case]) + 1


def check(case='crust', parts=('crust', 'grass', 'bush', 'forest')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Traits of plants that settle bare, dry, sunny rock first."""
    site = {"shaded": False, "damp": False, "animals": False}
    claims = {"ก": site["shaded"], "ข": site["damp"], "ค": "bare" in FACTS["crust"], "ง": site["animals"]}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'crust', "parts": ('crust', 'grass', 'bush', 'forest')}
VARIANTS = [{"case": c, "parts": ('bush', 'crust', 'forest', 'grass')} for c in PICTURE if c != 'crust']
ANSWER = solve(**PARAMS)
