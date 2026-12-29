"""Q60: warmth speeds evaporation, so water moves faster through the plant (ค)."""

PICTURE = {
    'gas': 'bubble',
    'round': 'detour',
    'sugar': 'sieve',
    'seal': 'plug',
}
# pipe: what happens in it
FACTS = {
    'bubble': 'gas blocks a water pipe',
    'detour': 'water leaves by the side pits',
    'sieve': 'sugar flows beside a companion cell',
    'plug': 'a plate sealed after a wound',
}
WANTED = {
    'gas': lambda f: "blocks" in f,
    'round': lambda f: "side pits" in f,
    'sugar': lambda f: "flows" in f,
    'seal': lambda f: "wound" in f,
}


def solve(case='gas', parts=('bubble', 'detour', 'sieve', 'plug')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='gas', parts=('bubble', 'detour', 'sieve', 'plug')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'gas', "parts": ('bubble', 'detour', 'sieve', 'plug')}
VARIANTS = [{"case": c, "parts": ('sieve', 'bubble', 'plug', 'detour')} for c in PICTURE if c != 'gas']
ANSWER = solve(**PARAMS)
