"""Q42: molluscs have a foot, a mantle and a trochophore larva (ค)."""

PICTURE = {
    'foot': 'mollusc',
    'smooth': 'roundworm',
    'sting': 'cnidarian',
    'tube': 'echinoderm',
}
# group: its mark
FACTS = {
    'mollusc': 'soft foot under a mantle and shell',
    'roundworm': 'smooth body with no rings',
    'cnidarian': 'stinging tentacles around one opening',
    'echinoderm': 'spines and tube feet',
}
WANTED = {
    'foot': lambda f: "mantle" in f,
    'smooth': lambda f: "no rings" in f,
    'sting': lambda f: "stinging" in f,
    'tube': lambda f: "tube feet" in f,
}


def solve(case='foot', parts=('mollusc', 'roundworm', 'cnidarian', 'echinoderm')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='foot', parts=('mollusc', 'roundworm', 'cnidarian', 'echinoderm')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'foot', "parts": ('mollusc', 'roundworm', 'cnidarian', 'echinoderm')}
VARIANTS = [{"case": c, "parts": ('cnidarian', 'mollusc', 'echinoderm', 'roundworm')} for c in PICTURE if c != 'foot']
ANSWER = solve(**PARAMS)
