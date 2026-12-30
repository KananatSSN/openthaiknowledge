"""Q78: the snail thrived once carried here, so only getting here had held it back (ค)."""

PICTURE = {
    'travel': 'sea',
    'eaten': 'stork',
    'cold': 'frost',
    'food': 'bare',
}
# barrier: why the snail is absent
FACTS = {
    'sea': 'it cannot get there by itself',
    'stork': 'it is eaten there',
    'frost': 'the water is too cold',
    'bare': 'there is nothing to eat',
}
WANTED = {
    'travel': lambda f: "by itself" in f,
    'eaten': lambda f: "eaten" in f,
    'cold': lambda f: "cold" in f,
    'food': lambda f: "nothing to eat" in f,
}


def solve(case='travel', parts=('sea', 'stork', 'frost', 'bare')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='travel', parts=('sea', 'stork', 'frost', 'bare')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Drop every barrier that would still stop a snail carried here by people."""
    thrives_once_here = True
    barriers = {"ก": "bare", "ข": "stork", "ค": "sea", "ง": "frost"}
    stays = {name for name, why in FACTS.items() if "by itself" not in why}
    return [mark for mark, name in barriers.items() if not (thrives_once_here and name in stays)]


PARAMS = {"case": 'travel', "parts": ('sea', 'stork', 'frost', 'bare')}
VARIANTS = [{"case": c, "parts": ('frost', 'sea', 'bare', 'stork')} for c in PICTURE if c != 'travel']
ANSWER = solve(**PARAMS)
