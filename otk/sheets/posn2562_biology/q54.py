"""Q54: photosystem II sits in the stacked grana (ก)."""

PICTURE = {
    'stack': 'stack',
    'bridge': 'bridge',
    'fluid': 'fluid',
    'inside': 'inside',
}
# place: what is there
FACTS = {
    'stack': 'stacked sheets where photosystem II sits',
    'bridge': 'single sheets with photosystem I',
    'fluid': 'where carbon dioxide is fixed',
    'inside': 'space where protons gather',
}
WANTED = {
    'stack': lambda f: "system II" in f,
    'bridge': lambda f: "single" in f,
    'fluid': lambda f: "fixed" in f,
    'inside': lambda f: "protons" in f,
}


def solve(case='stack', parts=('stack', 'bridge', 'fluid', 'inside')):
    return parts.index(PICTURE[case]) + 1


def check(case='stack', parts=('stack', 'bridge', 'fluid', 'inside')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which membranes hold photosystem II."""
    homes = {name for name, text in FACTS.items() if text.endswith("photosystem II sits")}
    rows = {"ก": {"stack"}, "ข": {"fluid"}, "ค": {"fluid", "bridge"}, "ง": {"stack", "bridge"}}
    return [mark for mark, places in rows.items() if places == homes]


PARAMS = {"case": 'stack', "parts": ('stack', 'bridge', 'fluid', 'inside')}
VARIANTS = [{"case": c, "parts": ('fluid', 'stack', 'inside', 'bridge')} for c in PICTURE if c != 'stack']
ANSWER = solve(**PARAMS)
