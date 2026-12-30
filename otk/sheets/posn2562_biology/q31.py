"""Q31: waking the salivary glands is the work of the parasympathetic nerves (ก)."""

PICTURE = {
    'fight': 'fight',
    'rest': 'rest',
    'will': 'will',
    'gland': 'gland',
}
# route: (length of the first nerve cell, of the second, what it works on)
FACTS = {
    'fight': ('short', 'long', 'organ'),
    'rest': ('long', 'short', 'organ'),
    'will': ('whole way', None, 'skeletal muscle'),
    'gland': ('whole way', None, 'gland that empties into blood'),
}
WANTED = {
    'fight': lambda f: f[0] == "short",
    'rest': lambda f: f[0] == "long",
    'will': lambda f: "muscle" in f[2],
    'gland': lambda f: "blood" in f[2],
}


def solve(case='fight', parts=('fight', 'rest', 'will', 'gland')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='fight', parts=('fight', 'rest', 'will', 'gland')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Fight-or-flight work against the four choices."""
    fight_or_flight = {"faster heart", "adrenaline out", "glycogen broken down"}
    assert "blood" in FACTS["gland"][2]                     # how adrenaline gets out
    options = {"ก": "saliva flows", "ข": "faster heart", "ค": "adrenaline out", "ง": "glycogen broken down"}
    return [mark for mark, work in options.items() if work not in fight_or_flight]


PARAMS = {"case": 'fight', "parts": ('fight', 'rest', 'will', 'gland')}
VARIANTS = [{"case": c, "parts": ('will', 'fight', 'gland', 'rest')} for c in PICTURE if c != 'fight']
ANSWER = solve(**PARAMS)
