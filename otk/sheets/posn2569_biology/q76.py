"""Q76: a virus already inside epithelial cells is dealt with by cytotoxic T cells, which bind and kill the infected
cells (ข)."""

PICTURE = {
    'infected': 'cytotoxic_t',
    'antibody': 'plasma_cell',
    'signal': 'helper_t',
    'swallow': 'phagocyte',
}
# cell: (acts on, how)
FACTS = {
    'cytotoxic_t': ('infected cell', 'kills it'),
    'helper_t': ('other immune cells', 'sends signals'),
    'plasma_cell': ('free virus', 'makes antibodies'),
    'phagocyte': ('germs outside cells', 'swallows them'),
}
WANTED = {
    'infected': lambda f: f[0] == "infected cell",
    'antibody': lambda f: "antibodies" in f[1],
    'signal': lambda f: "signals" in f[1],
    'swallow': lambda f: "swallows" in f[1],
}


def solve(case='infected', parts=('cytotoxic_t', 'helper_t', 'plasma_cell', 'phagocyte')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='infected', parts=('cytotoxic_t', 'helper_t', 'plasma_cell', 'phagocyte')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'infected', "parts": ('cytotoxic_t', 'helper_t', 'plasma_cell', 'phagocyte')}
VARIANTS = [{"case": c, "parts": ('plasma_cell', 'cytotoxic_t', 'phagocyte', 'helper_t')} for c in PICTURE if c != 'infected']
ANSWER = solve(**PARAMS)
