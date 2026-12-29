"""Q107: only flowering plants enclose their seeds in fruit: broccoli and Afgekia (ค). Gnetum and Ginkgo bear naked seeds;
quillworts and ferns bear none."""

PICTURE = {
    'fruit': 'pod',
    'none': 'fern',
    'cone': 'pine',
    'ginkgo': 'ginkgo',
}
# plant: (seeds?, in a fruit?, detail)
FACTS = {
    'pod': (True, True, 'pod'),
    'ginkgo': (True, False, 'fan-shaped leaves'),
    'pine': (True, False, 'cone scales'),
    'fern': (False, False, 'spore cases'),
}
WANTED = {
    'fruit': lambda f: f[1],
    'none': lambda f: not f[0],
    'cone': lambda f: "cone" in f[2],
    'ginkgo': lambda f: "fan" in f[2],
}


def solve(case='fruit', parts=('pod', 'ginkgo', 'pine', 'fern')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='fruit', parts=('pod', 'ginkgo', 'pine', 'fern')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """In which printed pair do both plants flower, and so set fruit?"""
    flowering = {"broccoli", "afgekia"}
    pairs = {"ก": {"quillwort", "gnetum"}, "ข": {"ginkgo", "climbing fern"}, "ค": {"broccoli", "afgekia"}, "ง": {"vegetable fern", "water clover"}}
    return [option for option, pair in pairs.items() if pair <= flowering]


PARAMS = {"case": 'fruit', "parts": ('pod', 'ginkgo', 'pine', 'fern')}
VARIANTS = [{"case": c, "parts": ('pine', 'pod', 'fern', 'ginkgo')} for c in PICTURE if c != 'fruit']
ANSWER = solve(**PARAMS)
