"""Q37: sympathetic neurons after the ganglion make artery muscle contract (ข)."""

PICTURE = {
    'artery': 's_second',
    's_first': 's_first',
    'p_first': 'p_first',
    'p_second': 'p_second',
}
# neuron: (nerve side, place in the chain, what the chain ends on)
FACTS = {
    's_first': ('sympathetic', 'before the ganglion', 'artery'),
    's_second': ('sympathetic', 'after the ganglion', 'artery'),
    'p_first': ('parasympathetic', 'before the ganglion', 'gut'),
    'p_second': ('parasympathetic', 'after the ganglion', 'gut'),
}
WANTED = {
    'artery': lambda f: f[1].startswith("after") and f[2] == "artery",
    's_first': lambda f: f[1].startswith("before") and f[0] == "sympathetic",
    'p_first': lambda f: f[1].startswith("before") and f[2] == "gut",
    'p_second': lambda f: f[1].startswith("after") and f[2] == "gut",
}


def solve(case='artery', parts=('s_first', 's_second', 'p_first', 'p_second')):
    return parts.index(PICTURE[case]) + 1


def check(case='artery', parts=('s_first', 's_second', 'p_first', 'p_second')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The neuron that touches artery muscle."""
    options = {"ก": "s_first", "ข": "s_second", "ค": "p_first", "ง": "p_second"}
    return [mark for mark, name in options.items() if FACTS[name][1:] == ("after the ganglion", "artery")]


PARAMS = {"case": 'artery', "parts": ('s_first', 's_second', 'p_first', 'p_second')}
VARIANTS = [{"case": c, "parts": ('p_first', 's_first', 'p_second', 's_second')} for c in PICTURE if c != 'artery']
ANSWER = solve(**PARAMS)
