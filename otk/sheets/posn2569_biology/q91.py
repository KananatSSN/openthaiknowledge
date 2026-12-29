"""Q91: progesterone is a steroid and meets its receptor inside the cell (ค); LH, insulin and adrenaline bind receptors on
the cell membrane."""

PICTURE = {
    'steroid': 'intracellular',
    'adrenaline': 'g_protein',
    'insulin': 'kinase',
    'ions': 'channel',
}
# receptor: (where, what binding does)
FACTS = {
    'g_protein': ('membrane', 'starts cAMP'),
    'kinase': ('membrane', 'adds phosphate'),
    'intracellular': ('inside', 'turns genes on'),
    'channel': ('membrane', 'lets ions in'),
}
WANTED = {
    'steroid': lambda f: f[0] == "inside",
    'adrenaline': lambda f: "cAMP" in f[1],
    'insulin': lambda f: "phosphate" in f[1],
    'ions': lambda f: "ions" in f[1],
}


def solve(case='steroid', parts=('g_protein', 'kinase', 'intracellular', 'channel')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='steroid', parts=('g_protein', 'kinase', 'intracellular', 'channel')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which printed hormone has its receptor in a different place from the rest?"""
    kind = {"ก": "protein", "ข": "protein", "ค": "steroid", "ง": "amine"}      # LH, insulin, progesterone, adrenaline
    place = {option: "inside" if made_of == "steroid" else "membrane" for option, made_of in kind.items()}
    return [option for option in place if list(place.values()).count(place[option]) == 1]


PARAMS = {"case": 'steroid', "parts": ('g_protein', 'kinase', 'intracellular', 'channel')}
VARIANTS = [{"case": c, "parts": ('intracellular', 'g_protein', 'channel', 'kinase')} for c in PICTURE if c != 'steroid']
ANSWER = solve(**PARAMS)
