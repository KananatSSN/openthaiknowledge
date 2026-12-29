"""Q10: the Golgi body sends pump proteins to the membrane; the other three statements are wrong (ค)."""

PICTURE = {
    'supply': 'golgi',
    'vitamin': 'lipid',
    'downhill': 'carrier',
    'aqua': 'water',
}
# picture: how things cross
FACTS = {
    'golgi': 'vesicle brings a pump',
    'lipid': 'straight through the lipids',
    'carrier': 'down through a carrier',
    'water': 'water through a channel',
}
WANTED = {
    'supply': lambda f: "vesicle" in f,
    'vitamin': lambda f: "lipids" in f,
    'downhill': lambda f: "carrier" in f,
    'aqua': lambda f: "water" in f,
}


def solve(case='supply', parts=('golgi', 'lipid', 'carrier', 'water')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='supply', parts=('golgi', 'lipid', 'carrier', 'water')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'supply', "parts": ('golgi', 'lipid', 'carrier', 'water')}
VARIANTS = [{"case": c, "parts": ('carrier', 'golgi', 'water', 'lipid')} for c in PICTURE if c != 'supply']
ANSWER = solve(**PARAMS)
