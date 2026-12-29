"""Q44: making ammonia costs less energy than making urea, so ง is the false claim."""

PICTURE = {
    'cheap': 'fish',
    'dry': 'bird',
    'desert': 'desert_rat',
    'middle': 'frog',
}
# animal: (nitrogen waste, drops of water lost with the same nitrogen)
FACTS = {
    'fish': ('ammonia', 10),
    'frog': ('urea', 4),
    'desert_rat': ('urea', 1),
    'bird': ('uric acid', 0),
}
WANTED = {
    'cheap': lambda f: f[0] == "ammonia",
    'dry': lambda f: f[1] == 0,
    'desert': lambda f: f == ("urea", 1),
    'middle': lambda f: f[0] == "urea" and f[1] > 1,
}


def solve(case='cheap', parts=('fish', 'frog', 'desert_rat', 'bird')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cheap', parts=('fish', 'frog', 'desert_rat', 'bird')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'cheap', "parts": ('fish', 'frog', 'desert_rat', 'bird')}
VARIANTS = [{"case": c, "parts": ('desert_rat', 'fish', 'bird', 'frog')} for c in PICTURE if c != 'cheap']
ANSWER = solve(**PARAMS)
