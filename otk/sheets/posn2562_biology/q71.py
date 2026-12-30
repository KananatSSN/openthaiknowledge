"""Q71: the first opening becomes the anus in deuterostomes, and the amnion cushions and keeps water in (ข)."""

PICTURE = {
    'human': 'human',
    'lancelet': 'lancelet',
    'squirt': 'squirt',
    'lamprey': 'lamprey',
}
# animal: (where the stiff rod lies, kept by the grown animal)
FACTS = {
    'lancelet': ('from nose to tail', True),
    'squirt': ('only in the tail of the larva', False),
    'lamprey': ('along the back with small arches', True),
    'human': ('shrunk to the cores of the discs', True),
}
WANTED = {
    'human': lambda f: "discs" in f[0],
    'lancelet': lambda f: "nose" in f[0],
    'squirt': lambda f: not f[1],
    'lamprey': lambda f: "arches" in f[0],
}


def solve(case='human', parts=('lancelet', 'squirt', 'lamprey', 'human')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='human', parts=('lancelet', 'squirt', 'lamprey', 'human')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Judge the four claims."""
    weeks_from_fertilisation = (30 - 14) / 7                # last period 30 days ago
    true = {1: True, 2: True, 3: "discs" not in FACTS["human"][0], 4: weeks_from_fertilisation >= 8}
    rows = {"ก": {1, 3}, "ข": {1, 2}, "ค": {2, 3}, "ง": {2, 4}}
    return [mark for mark, row in rows.items() if row == {n for n, holds in true.items() if holds}]


PARAMS = {"case": 'human', "parts": ('lancelet', 'squirt', 'lamprey', 'human')}
VARIANTS = [{"case": c, "parts": ('lamprey', 'lancelet', 'human', 'squirt')} for c in PICTURE if c != 'human']
ANSWER = solve(**PARAMS)
