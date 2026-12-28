"""Q52: which statement about phloem is wrong? Sucrose is loaded from the companion cell into the sieve tube, not the
other way (ค). In ง the sink's water potential is indeed higher, though pressure is what drives the flow."""

PICTURE = {
    'source': 'source_bulb',
    'sink': 'sink_bulb',
    'phloem': 'top_tube',
    'xylem': 'return_tube',
}
# part: (sucrose in it, water moves, stands for)
FACTS = {
    'source_bulb': ('much', 'in', 'leaf'),
    'sink_bulb': ('little', 'out', 'root'),
    'top_tube': ('moving', 'along', 'phloem'),
    'return_tube': ('none', 'back', 'xylem'),
}
WANTED = {
    'source': lambda f: f[1] == "in",
    'sink': lambda f: f[1] == "out",
    'phloem': lambda f: f[2] == "phloem",
    'xylem': lambda f: f[2] == "xylem",
}


def solve(case='source', parts=('source_bulb', 'sink_bulb', 'top_tube', 'return_tube')):
    return parts.index(PICTURE[case]) + 1


def check(case='source', parts=('source_bulb', 'sink_bulb', 'top_tube', 'return_tube')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'source', "parts": ('source_bulb', 'sink_bulb', 'top_tube', 'return_tube')}
VARIANTS = [{"case": c, "parts": ('top_tube', 'source_bulb', 'return_tube', 'sink_bulb')} for c in PICTURE if c != 'source']
ANSWER = solve(**PARAMS)
