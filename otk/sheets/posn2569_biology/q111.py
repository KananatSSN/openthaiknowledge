"""Q111: sea urchins and starfish have an endoskeleton of plates under the skin, so ก is the wrong statement."""

PICTURE = {
    'plates': 'starfish',
    'outside': 'crab',
    'fluid': 'earthworm',
    'bones': 'fish',
}
# animal: (where the skeleton is, made of)
FACTS = {
    'starfish': ('inside', 'plates'),
    'crab': ('outside', 'shell'),
    'earthworm': ('none', 'fluid'),
    'fish': ('inside', 'bones'),
}
WANTED = {
    'plates': lambda f: f == ("inside", "plates"),
    'outside': lambda f: f[0] == "outside",
    'fluid': lambda f: f[1] == "fluid",
    'bones': lambda f: f[1] == "bones",
}


def solve(case='plates', parts=('starfish', 'crab', 'earthworm', 'fish')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='plates', parts=('starfish', 'crab', 'earthworm', 'fish')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'plates', "parts": ('starfish', 'crab', 'earthworm', 'fish')}
VARIANTS = [{"case": c, "parts": ('earthworm', 'starfish', 'fish', 'crab')} for c in PICTURE if c != 'plates']
ANSWER = solve(**PARAMS)
