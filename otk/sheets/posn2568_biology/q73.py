"""Q73: diatoms have no cilia; they glide or drift inside a glassy case (ง is wrong)."""

PICTURE = {
    'none': 'diatom',
    'flow': 'amoeba',
    'whip': 'euglena',
    'hairs': 'paramecium',
}
# cell: moves with
FACTS = {
    'amoeba': 'pseudopods',
    'euglena': 'flagellum',
    'paramecium': 'cilia',
    'diatom': 'none of these',
}
WANTED = {
    'none': lambda f: f == "none of these",
    'flow': lambda f: f == "pseudopods",
    'whip': lambda f: f == "flagellum",
    'hairs': lambda f: f == "cilia",
}


def solve(case='none', parts=('amoeba', 'euglena', 'paramecium', 'diatom')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='none', parts=('amoeba', 'euglena', 'paramecium', 'diatom')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'none', "parts": ('amoeba', 'euglena', 'paramecium', 'diatom')}
VARIANTS = [{"case": c, "parts": ('paramecium', 'amoeba', 'diatom', 'euglena')} for c in PICTURE if c != 'none']
ANSWER = solve(**PARAMS)
