"""Q43: only chytrids make swimming spores and gametes (ก)."""

PICTURE = {
    'swims': 'swim',
    'zygo': 'ball',
    'asco': 'sack',
    'basidio': 'club',
}
# fungus: (phylum, how the spores sit, can they swim?)
FACTS = {
    'swim': ('Chytridiomycota', 'with a tail', True),
    'ball': ('Zygomycota', 'many in a round case', False),
    'sack': ('Ascomycota', 'eight in a sack', False),
    'club': ('Basidiomycota', 'four on a club', False),
}
WANTED = {
    'swims': lambda f: f[2],
    'zygo': lambda f: "round" in f[1],
    'asco': lambda f: "sack" in f[1],
    'basidio': lambda f: "club" in f[1],
}


def solve(case='swims', parts=('swim', 'ball', 'sack', 'club')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='swims', parts=('swim', 'ball', 'sack', 'club')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The phylum whose reproductive cells swim."""
    options = {"ก": "Chytridiomycota", "ข": "Zygomycota", "ค": "Ascomycota", "ง": "Basidiomycota"}
    swims = {name: moves for name, _, moves in FACTS.values()}
    return [mark for mark, name in options.items() if swims[name]]


PARAMS = {"case": 'swims', "parts": ('swim', 'ball', 'sack', 'club')}
VARIANTS = [{"case": c, "parts": ('sack', 'swim', 'club', 'ball')} for c in PICTURE if c != 'swims']
ANSWER = solve(**PARAMS)
