"""Q32: staggering and lost balance point to the cerebellum (ข)."""

PICTURE = {
    'stagger': 'cerebellum',
    'breath': 'brainstem',
    'words': 'cerebrum',
    'heat': 'hypothalamus',
}
# part: its work
FACTS = {
    'cerebrum': 'thought and willed movement',
    'cerebellum': 'balance and smooth movement',
    'brainstem': 'breathing and heartbeat',
    'hypothalamus': 'body heat, thirst and hunger',
}
WANTED = {
    'stagger': lambda f: "balance" in f,
    'breath': lambda f: "breathing" in f,
    'words': lambda f: "thought" in f,
    'heat': lambda f: "heat" in f,
}


def solve(case='stagger', parts=('cerebrum', 'cerebellum', 'brainstem', 'hypothalamus')):
    return parts.index(PICTURE[case]) + 1


def check(case='stagger', parts=('cerebrum', 'cerebellum', 'brainstem', 'hypothalamus')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'stagger', "parts": ('cerebrum', 'cerebellum', 'brainstem', 'hypothalamus')}
VARIANTS = [{"case": c, "parts": ('brainstem', 'cerebrum', 'hypothalamus', 'cerebellum')} for c in PICTURE if c != 'stagger']
ANSWER = solve(**PARAMS)
