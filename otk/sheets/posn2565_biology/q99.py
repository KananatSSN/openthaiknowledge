"""Q99: a microvillus is held up by actin, which also drives a pseudopodium (ค)."""

PICTURE = {
    'actin': 'amoeba',
    'short': 'cilia',
    'whip': 'flagellum',
    'pull': 'spindle',
}
# movement: what drives it
FACTS = {
    'cilia': 'microtubules in many short hairs',
    'flagellum': 'microtubules in one long whip',
    'amoeba': 'actin pushes the cell forward',
    'spindle': 'microtubules pull chromosomes',
}
WANTED = {
    'actin': lambda f: "actin" in f,
    'short': lambda f: "many short" in f,
    'whip': lambda f: "one long" in f,
    'pull': lambda f: "chromosomes" in f,
}


def solve(case='actin', parts=('cilia', 'flagellum', 'amoeba', 'spindle')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='actin', parts=('cilia', 'flagellum', 'amoeba', 'spindle')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Movements that use the fibre inside a microvillus."""
    microvillus = "actin"
    options = {"ก": "cilia", "ข": "flagellum", "ค": "amoeba", "ง": "spindle"}
    return [mark for mark, part in options.items() if microvillus in FACTS[part]]


PARAMS = {"case": 'actin', "parts": ('cilia', 'flagellum', 'amoeba', 'spindle')}
VARIANTS = [{"case": c, "parts": ('amoeba', 'cilia', 'spindle', 'flagellum')} for c in PICTURE if c != 'actin']
ANSWER = solve(**PARAMS)
