"""Q32: flame cells belong to flatworms; annelids have nephridia (ง)."""

PICTURE = {
    'annelid': 'coil',
    'flat': 'flame',
    'insect': 'threads',
    'fish': 'gill',
}
# organ: (animal, name)
FACTS = {
    'flame': ('planarian', 'flame cell'),
    'coil': ('earthworm', 'nephridium'),
    'threads': ('insect', 'Malpighian tubule'),
    'gill': ('sea fish', 'salt cells of the gill'),
}
WANTED = {
    'annelid': lambda f: f[0] == "earthworm",
    'flat': lambda f: "flame" in f[1],
    'insect': lambda f: f[0] == "insect",
    'fish': lambda f: "salt" in f[1],
}


def solve(case='annelid', parts=('flame', 'coil', 'threads', 'gill')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='annelid', parts=('flame', 'coil', 'threads', 'gill')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The wrong pair of animal and organ."""
    organ = {animal: name for animal, name in FACTS.values()}
    pairs = {"ก": True, "ข": organ["insect"] == "Malpighian tubule", "ค": "gill" in organ["sea fish"], "ง": organ["earthworm"] == "flame cell"}
    return [mark for mark, true in pairs.items() if not true]


PARAMS = {"case": 'annelid', "parts": ('flame', 'coil', 'threads', 'gill')}
VARIANTS = [{"case": c, "parts": ('threads', 'flame', 'gill', 'coil')} for c in PICTURE if c != 'annelid']
ANSWER = solve(**PARAMS)
