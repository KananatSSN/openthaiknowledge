"""Q11: gut cells need ATP to take A in, so they use a membrane protein that pumps it (ข)."""

PICTURE = {
    'pump': 'active',
    'free': 'helped',
    'closed': 'none',
    'mixed': 'both',
}
# cells: percent left outside (without ATP poison, with it)
FACTS = {
    'helped': (50, 50),
    'active': (20, 100),
    'none': (100, 100),
    'both': (20, 60),
}
WANTED = {
    'pump': lambda f: f[0] < 100 == f[1],
    'free': lambda f: f[0] == f[1] < 100,
    'closed': lambda f: min(f) == 100,
    'mixed': lambda f: f[0] < f[1] < 100,
}


def solve(case='pump', parts=('helped', 'active', 'none', 'both')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pump', parts=('helped', 'active', 'none', 'both')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """A carries a charge, so it cannot cross the lipid; compare the two cells of the table."""
    charged = True
    falls = {"red cell": (True, True), "gut cell": (True, False)}        # (without the poison, with it)
    active = {cell: a and not b for cell, (a, b) in falls.items()}
    protein = {cell: charged or active[cell] for cell in falls}
    claims = {"ก": not protein["red cell"], "ข": protein["gut cell"], "ค": False, "ง": not active["gut cell"] and not charged}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'pump', "parts": ('helped', 'active', 'none', 'both')}
VARIANTS = [{"case": c, "parts": ('none', 'helped', 'both', 'active')} for c in PICTURE if c != 'pump']
ANSWER = solve(**PARAMS)
