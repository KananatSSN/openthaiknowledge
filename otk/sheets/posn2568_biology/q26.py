"""Q26: a carrier mother and a healthy father give a daughter 2 genotypes for haemophilia; MN x MN gives 3, so 6 in all (ง)."""

PICTURE = {
    'must': 'sure_carrier',
    'half': 'maybe_carrier',
    'none': 'clear_male',
    'gives': 'affected',
}
# person: (sex, ill, chance of holding the allele)
FACTS = {
    'sure_carrier': ('f', False, 1.0),
    'affected': ('m', True, 1.0),
    'clear_male': ('m', False, 0.0),
    'maybe_carrier': ('f', False, 0.5),
}
WANTED = {
    'must': lambda f: f[0] == "f" and f[2] == 1,
    'half': lambda f: f[2] == 0.5,
    'none': lambda f: f[2] == 0,
    'gives': lambda f: f[1],
}


def solve(case='must', parts=('sure_carrier', 'affected', 'clear_male', 'maybe_carrier')):
    return parts.index(PICTURE[case]) + 1


def check(case='must', parts=('sure_carrier', 'affected', 'clear_male', 'maybe_carrier')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'must', "parts": ('sure_carrier', 'affected', 'clear_male', 'maybe_carrier')}
VARIANTS = [{"case": c, "parts": ('clear_male', 'sure_carrier', 'maybe_carrier', 'affected')} for c in PICTURE if c != 'must']
ANSWER = solve(**PARAMS)
