"""Q45: which tissue can become the apical meristem of a (side) root? The pericycle (ข), which divides and pushes
out through the endodermis, cortex and epidermis."""

PICTURE = {
    'side root': 'pericycle',
    'suberin band': 'endodermis',
    'root hairs': 'epidermis',
    'stores food': 'cortex',
}
# layer: (place from the outside, what is special about it)
FACTS = {
    'epidermis': (1, 'hairs'),
    'cortex': (2, 'many layers of parenchyma'),
    'endodermis': (3, 'Casparian strip'),
    'pericycle': (4, 'can divide again'),
}
WANTED = {
    'side root': lambda f: f[1] == "can divide again" and f[0] == max(g[0] for g in FACTS.values()),
    'suberin band': lambda f: "Casparian" in f[1],
    'root hairs': lambda f: f[1] == "hairs",
    'stores food': lambda f: "parenchyma" in f[1],
}


def solve(case='side root', parts=('epidermis', 'cortex', 'endodermis', 'pericycle')):
    return parts.index(PICTURE[case]) + 1


def check(case='side root', parts=('epidermis', 'cortex', 'endodermis', 'pericycle')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'side root', "parts": ('epidermis', 'cortex', 'endodermis', 'pericycle')}
VARIANTS = [{"case": c, "parts": ('endodermis', 'epidermis', 'pericycle', 'cortex')} for c in PICTURE if c != 'side root']
ANSWER = solve(**PARAMS)
