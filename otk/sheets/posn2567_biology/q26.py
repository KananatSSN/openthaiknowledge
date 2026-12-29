"""Q26: the champak flower is complete; the Jatropha flower has one sex only, so it is incomplete (ข)."""

PICTURE = {
    'one_sex': 'jatropha_male',
    'beneath': 'crinum',
    'axis': 'champak',
    'sunk': 'lotus',
}
# flower: (where the ovary sits, separate pistils, has stamens)
FACTS = {
    'champak': ('above', 9, True),
    'lotus': ('above', 7, True),
    'crinum': ('below', 1, True),
    'jatropha_male': ('none', 0, True),
}
WANTED = {
    'one_sex': lambda f: f[1] == 0,
    'beneath': lambda f: f[0] == "below",
    'axis': lambda f: f[1] == 9,
    'sunk': lambda f: f[1] == 7,
}


def solve(case='one_sex', parts=('champak', 'lotus', 'crinum', 'jatropha_male')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='one_sex', parts=('champak', 'lotus', 'crinum', 'jatropha_male')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'one_sex', "parts": ('champak', 'lotus', 'crinum', 'jatropha_male')}
VARIANTS = [{"case": c, "parts": ('crinum', 'champak', 'jatropha_male', 'lotus')} for c in PICTURE if c != 'one_sex']
ANSWER = solve(**PARAMS)
