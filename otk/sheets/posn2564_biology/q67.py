"""Q67: DNA in a sperm head is packed tightly, not loosely (ง is the false claim)."""

PICTURE = {
    'nucleus': 'nucleus',
    'cap': 'cap',
    'power': 'middle',
    'tail': 'tail',
}
# part: what is there
FACTS = {
    'cap': "enzymes that open the egg's coat",
    'nucleus': 'tightly packed DNA',
    'middle': 'mitochondria that make ATP',
    'tail': 'microtubules set nine and two',
}
WANTED = {
    'nucleus': lambda f: "DNA" in f,
    'cap': lambda f: "enzymes" in f,
    'power': lambda f: "ATP" in f,
    'tail': lambda f: "nine and two" in f,
}


def solve(case='nucleus', parts=('cap', 'nucleus', 'middle', 'tail')):
    return parts.index(PICTURE[case]) + 1


def check(case='nucleus', parts=('cap', 'nucleus', 'middle', 'tail')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim about the lettered parts is false."""
    claims = {"ก": "egg's coat" in FACTS["cap"], "ข": "mitochondria" in FACTS["middle"], "ค": "nine and two" in FACTS["tail"], "ง": "tightly" not in FACTS["nucleus"]}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'nucleus', "parts": ('cap', 'nucleus', 'middle', 'tail')}
VARIANTS = [{"case": c, "parts": ('middle', 'cap', 'tail', 'nucleus')} for c in PICTURE if c != 'nucleus']
ANSWER = solve(**PARAMS)
