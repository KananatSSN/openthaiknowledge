"""Q53: rubisco adds carbon dioxide to ribulose bisphosphate (ค); protons flow from the lumen to the stroma."""

PICTURE = {
    'fix': 'rubisco',
    'atp': 'synthase',
    'nadph': 'reductase',
    'oxygen': 'water_split',
}
# place: (what it makes, light reactions)
FACTS = {
    'water_split': ('O2', True),
    'synthase': ('ATP', True),
    'reductase': ('NADPH', True),
    'rubisco': ('3-PGA', False),
}
WANTED = {
    'fix': lambda f: not f[1],
    'atp': lambda f: f[0] == "ATP",
    'nadph': lambda f: f[0] == "NADPH",
    'oxygen': lambda f: f[0] == "O2",
}


def solve(case='fix', parts=('water_split', 'synthase', 'reductase', 'rubisco')):
    return parts.index(PICTURE[case]) + 1


def check(case='fix', parts=('water_split', 'synthase', 'reductase', 'rubisco')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'fix', "parts": ('water_split', 'synthase', 'reductase', 'rubisco')}
VARIANTS = [{"case": c, "parts": ('reductase', 'water_split', 'rubisco', 'synthase')} for c in PICTURE if c != 'fix']
ANSWER = solve(**PARAMS)
