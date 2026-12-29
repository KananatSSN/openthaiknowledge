"""Q84: fireflies court with flashes of light, a visual signal (ข)."""

PICTURE = {
    'light': 'firefly',
    'sound': 'cicada',
    'scent': 'silk_moth',
    'touch': 'snails',
}
# animal: channel
FACTS = {
    'firefly': 'visual',
    'cicada': 'auditory',
    'silk_moth': 'chemical',
    'snails': 'tactile',
}
WANTED = {
    'light': lambda f: f == "visual",
    'sound': lambda f: f == "auditory",
    'scent': lambda f: f == "chemical",
    'touch': lambda f: f == "tactile",
}


def solve(case='light', parts=('firefly', 'cicada', 'silk_moth', 'snails')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='light', parts=('firefly', 'cicada', 'silk_moth', 'snails')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'light', "parts": ('firefly', 'cicada', 'silk_moth', 'snails')}
VARIANTS = [{"case": c, "parts": ('silk_moth', 'firefly', 'snails', 'cicada')} for c in PICTURE if c != 'light']
ANSWER = solve(**PARAMS)
