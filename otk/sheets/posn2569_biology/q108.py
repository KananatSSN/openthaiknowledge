"""Q108: M is a shark, N a lamprey or hagfish, O a bony fish and P an amphibian. N has no paired fins, so ข is wrong."""

PICTURE = {
    'no jaws': 'lamprey',
    'cartilage': 'shark',
    'cover': 'bony_fish',
    'three': 'frog',
}
# animal: (skeleton, jaws?, gill cover?, heart chambers)
FACTS = {
    'shark': ('cartilage', True, False, 2),
    'lamprey': ('cartilage', False, False, 2),
    'bony_fish': ('bone', True, True, 2),
    'frog': ('bone', True, False, 3),
}
WANTED = {
    'no jaws': lambda f: not f[1],
    'cartilage': lambda f: f[0] == "cartilage" and f[1],
    'cover': lambda f: f[2],
    'three': lambda f: f[3] == 3,
}


def solve(case='no jaws', parts=('shark', 'lamprey', 'bony_fish', 'frog')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='no jaws', parts=('shark', 'lamprey', 'bony_fish', 'frog')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'no jaws', "parts": ('shark', 'lamprey', 'bony_fish', 'frog')}
VARIANTS = [{"case": c, "parts": ('bony_fish', 'shark', 'frog', 'lamprey')} for c in PICTURE if c != 'no jaws']
ANSWER = solve(**PARAMS)
