"""Q61: lignin in the wall makes water pipes strong (ข)."""

PICTURE = {
    'cave': 'bare',
    'stretch': 'rings',
    'firm': 'full',
    'air': 'bubble',
}
# pipe: (how the lignin lies, what happens)
FACTS = {
    'full': ('all over but for pits', 'stands firm'),
    'rings': ('in rings', 'stands firm and can still stretch'),
    'bare': ('none', 'caves in'),
    'bubble': ('all over but for pits', 'blocked by air'),
}
WANTED = {
    'cave': lambda f: f[0] == "none",
    'stretch': lambda f: "rings" in f[0],
    'firm': lambda f: f[1] == "stands firm",
    'air': lambda f: "air" in f[1],
}


def solve(case='cave', parts=('full', 'rings', 'bare', 'bubble')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cave', parts=('full', 'rings', 'bare', 'bubble')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What makes water pipes strong."""
    firm = {how for how, end in FACTS.values() if end.startswith("stands")}
    weak = {how for how, end in FACTS.values() if end == "caves in"}
    causes = {"ก": False, "ข": "none" not in firm and weak == {"none"}, "ค": False, "ง": False}  # pits thin the wall; dead cells cannot mend
    return [mark for mark, true in causes.items() if true]


PARAMS = {"case": 'cave', "parts": ('full', 'rings', 'bare', 'bubble')}
VARIANTS = [{"case": c, "parts": ('bare', 'full', 'bubble', 'rings')} for c in PICTURE if c != 'cave']
ANSWER = solve(**PARAMS)
