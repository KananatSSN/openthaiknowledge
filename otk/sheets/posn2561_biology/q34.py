"""Q34: sodium gates open, the membrane depolarises, potassium gates open, it repolarises (ค)."""

PICTURE = {
    'depolarise': 'rise',
    'repolarise': 'fall',
    'rest': 'rest',
    'dip': 'dip',
}
# moment: (sodium gate, potassium gate, voltage in mV)
FACTS = {
    'rest': ('shut', 'shut', -70),
    'rise': ('open', 'shut', 10),
    'fall': ('plugged', 'open', -10),
    'dip': ('shut', 'open', -85),
}
WANTED = {
    'depolarise': lambda f: f[0] == "open",
    'repolarise': lambda f: f[1] == "open" and f[2] > -70,
    'rest': lambda f: f[0] == f[1] == "shut",
    'dip': lambda f: f[2] < -70,
}


def solve(case='depolarise', parts=('rest', 'rise', 'fall', 'dip')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='depolarise', parts=('rest', 'rise', 'fall', 'dip')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Order of A depolarise, B repolarise, C sodium in, D potassium out."""
    cause = {"A": "C", "B": "D"}  # each change of voltage follows its ion
    assert FACTS["rise"][0] == "open" and FACTS["fall"][1] == "open"
    orders = {"ก": "ACBD", "ข": "BDAC", "ค": "CADB", "ง": "CBDA"}
    return [mark for mark, order in orders.items() if all(order.index(c) < order.index(v) for v, c in cause.items()) and order.index("A") < order.index("D")]


PARAMS = {"case": 'depolarise', "parts": ('rest', 'rise', 'fall', 'dip')}
VARIANTS = [{"case": c, "parts": ('fall', 'rest', 'dip', 'rise')} for c in PICTURE if c != 'depolarise']
ANSWER = solve(**PARAMS)
