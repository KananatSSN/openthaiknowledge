"""Q76: sound suits water animals, since it travels far in water (ข)."""

PICTURE = {
    'sound': 'whale',
    'scent': 'ants',
    'light': 'firefly',
    'dance': 'bee',
}
# signal: (animal, channel, why it suits)
FACTS = {
    'whale': ('whale', 'sound', 'goes far through water'),
    'ants': ('ants', 'scent', 'stays on the ground as a trail'),
    'firefly': ('firefly', 'light', 'is seen in the dark'),
    'bee': ('honey bee', 'dance', 'is felt inside the dark hive'),
}
WANTED = {
    'sound': lambda f: f[1] == "sound",
    'scent': lambda f: f[1] == "scent",
    'light': lambda f: f[1] == "light",
    'dance': lambda f: f[1] == "dance",
}


def solve(case='sound', parts=('whale', 'ants', 'firefly', 'bee')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='sound', parts=('whale', 'ants', 'firefly', 'bee')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The true claim about animal signals."""
    alone = {"firefly"}  # fireflies do not live in societies, yet they signal
    claims = {"ก": False, "ข": "water" in FACTS["whale"][2], "ค": not alone & set(FACTS), "ง": False}  # many signals are inborn; moths and yeasts also use scent signals
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'sound', "parts": ('whale', 'ants', 'firefly', 'bee')}
VARIANTS = [{"case": c, "parts": ('firefly', 'whale', 'bee', 'ants')} for c in PICTURE if c != 'sound']
ANSWER = solve(**PARAMS)
