"""Q52: in flowering plants fertilization happens in the embryo sac (ค)."""

PICTURE = {
    'embryo': 'egg',
    'store': 'polar',
    'coat': 'coat',
    'tube': 'tube',
}
# part: what becomes of it or what it does
FACTS = {
    'egg': 'joins a sperm and becomes the embryo',
    'polar': 'joins a sperm and becomes the food store',
    'coat': 'becomes the seed coat',
    'tube': 'brings the sperm in',
}
WANTED = {
    'embryo': lambda f: "embryo" in f,
    'store': lambda f: "food store" in f,
    'coat': lambda f: "seed coat" in f,
    'tube': lambda f: "brings" in f,
}


def solve(case='embryo', parts=('egg', 'polar', 'coat', 'tube')):
    return parts.index(PICTURE[case]) + 1


def check(case='embryo', parts=('egg', 'polar', 'coat', 'tube')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Where a flowering plant's sperm meets the egg."""
    holds = {"ก": {"sperm"}, "ข": {"pollen"}, "ค": {"egg", "polar"}, "ง": {"pollen"}}
    needed = {part for part, job in FACTS.items() if job.startswith("joins")}
    return [mark for mark, inside in holds.items() if needed <= inside]


PARAMS = {"case": 'embryo', "parts": ('egg', 'polar', 'coat', 'tube')}
VARIANTS = [{"case": c, "parts": ('coat', 'egg', 'tube', 'polar')} for c in PICTURE if c != 'embryo']
ANSWER = solve(**PARAMS)
