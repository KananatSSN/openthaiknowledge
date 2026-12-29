"""Q34: survival of the better suited is natural selection, not genetic drift (ค)."""

PICTURE = {
    'fit': 'selection',
    'storm': 'bottleneck',
    'island': 'founder',
    'join': 'gene_flow',
}
# event: (what changes the population, numbers left by chance)
FACTS = {
    'bottleneck': ('death', True),
    'founder': ('leaving', True),
    'selection': ('death', False),
    'gene_flow': ('arrival', False),
}
WANTED = {
    'fit': lambda f: f[0] == "death" and not f[1],
    'storm': lambda f: f[0] == "death" and f[1],
    'island': lambda f: f[0] == "leaving",
    'join': lambda f: f[0] == "arrival",
}


def solve(case='fit', parts=('bottleneck', 'founder', 'selection', 'gene_flow')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='fit', parts=('bottleneck', 'founder', 'selection', 'gene_flow')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'fit', "parts": ('bottleneck', 'founder', 'selection', 'gene_flow')}
VARIANTS = [{"case": c, "parts": ('selection', 'bottleneck', 'gene_flow', 'founder')} for c in PICTURE if c != 'fit']
ANSWER = solve(**PARAMS)
