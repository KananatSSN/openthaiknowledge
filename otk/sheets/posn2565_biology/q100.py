"""Q100: on the downstroke a bee's lengthwise muscles contract and the upright ones relax (ค)."""

PICTURE = {
    'bee_down': 'bee_down',
    'bee_up': 'bee_up',
    'fly_down': 'dragonfly_down',
    'fly_up': 'dragonfly_up',
}
# insect: (muscles joined to the wing itself, the stroke)
FACTS = {
    'bee_down': (False, 'down'),
    'bee_up': (False, 'up'),
    'dragonfly_down': (True, 'down'),
    'dragonfly_up': (True, 'up'),
}
WANTED = {
    'bee_down': lambda f: f == (False, "down"),
    'bee_up': lambda f: f == (False, "up"),
    'fly_down': lambda f: f == (True, "down"),
    'fly_up': lambda f: f == (True, "up"),
}


def solve(case='bee_down', parts=('bee_down', 'bee_up', 'dragonfly_down', 'dragonfly_up')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='bee_down', parts=('bee_down', 'bee_up', 'dragonfly_down', 'dragonfly_up')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """A bee's downstroke: lengthwise muscle A lifts the roof, wall muscle B lets go."""
    lifts_roof = {"A": True, "B": False}                      # a raised roof tips the wings down
    state = tuple("contract" if lifts_roof[name] else "relax" for name in "AB")
    kind = "agonism" if state[0] == state[1] else "antagonism"
    options = {"ก": ("agonism", "contract", "contract"), "ข": ("agonism", "relax", "relax"),
               "ค": ("antagonism", "contract", "relax"), "ง": ("antagonism", "relax", "contract")}
    return [mark for mark, row in options.items() if row == (kind, *state)]


PARAMS = {"case": 'bee_down', "parts": ('bee_down', 'bee_up', 'dragonfly_down', 'dragonfly_up')}
VARIANTS = [{"case": c, "parts": ('dragonfly_down', 'bee_down', 'dragonfly_up', 'bee_up')} for c in PICTURE if c != 'bee_down']
ANSWER = solve(**PARAMS)
