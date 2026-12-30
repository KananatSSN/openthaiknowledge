"""Q26: chlorenchyma, cork, fibre, sclereid run from the thinnest wall to the thickest (ข)."""

PICTURE = {
    'thin': 'green',
    'cork': 'cork',
    'fibre': 'fibre',
    'stone': 'stone',
}
# cell: (wall as a share of the half width in %, what tells it apart)
FACTS = {
    'green': (5, 'chloroplasts'),
    'cork': (11, 'empty, waxy brick'),
    'fibre': (42, 'long and narrow'),
    'stone': (68, 'branching pits'),
}
WANTED = {
    'thin': lambda f: f[0] < 10,
    'cork': lambda f: "waxy" in f[1],
    'fibre': lambda f: "long" in f[1],
    'stone': lambda f: f[0] > 60,
}


def solve(case='thin', parts=('green', 'cork', 'fibre', 'stone')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='thin', parts=('green', 'cork', 'fibre', 'stone')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Orders that rise from the thinnest wall to the thickest."""
    wall = {"chlorenchyma": FACTS["green"][0], "parenchyma": 5, "collenchyma": 25, "cork": FACTS["cork"][0], "fiber": FACTS["fibre"][0], "sclereid": FACTS["stone"][0]}
    orders = {"ก": ("collenchyma", "parenchyma", "fiber", "sclereid"), "ข": ("chlorenchyma", "cork", "fiber", "sclereid"),
              "ค": ("collenchyma", "chlorenchyma", "fiber", "sclereid"), "ง": ("cork", "chlorenchyma", "fiber", "sclereid")}
    return [mark for mark, order in orders.items() if all(wall[a] < wall[b] for a, b in zip(order, order[1:]))]


PARAMS = {"case": 'thin', "parts": ('green', 'cork', 'fibre', 'stone')}
VARIANTS = [{"case": c, "parts": ('fibre', 'green', 'stone', 'cork')} for c in PICTURE if c != 'thin']
ANSWER = solve(**PARAMS)
