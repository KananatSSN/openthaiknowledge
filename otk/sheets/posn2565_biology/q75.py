"""Q75: only the chain that starts from fallen leaves is a detritus chain (ง)."""

PICTURE = {
    'detritus': 'litter',
    'grazing': 'field',
    'water': 'pond',
    'seed': 'store',
}
# chain: what it starts from
FACTS = {
    'litter': 'dead leaves',
    'field': 'living grass',
    'pond': 'algae',
    'store': 'grain',
}
WANTED = {
    'detritus': lambda f: "dead" in f,
    'grazing': lambda f: "grass" in f,
    'water': lambda f: "algae" in f,
    'seed': lambda f: "grain" in f,
}


def solve(case='detritus', parts=('litter', 'field', 'pond', 'store')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='detritus', parts=('litter', 'field', 'pond', 'store')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'detritus', "parts": ('litter', 'field', 'pond', 'store')}
VARIANTS = [{"case": c, "parts": ('pond', 'litter', 'store', 'field')} for c in PICTURE if c != 'detritus']
ANSWER = solve(**PARAMS)
