"""Q53: one flower with ten one-seeded ovaries gives an aggregate fruit (ข)."""

PICTURE = {
    'group': 'aggregate',
    'many': 'multiple',
    'one_seed': 'simple',
    'pod': 'pod',
}
# fruit: (flowers used, ovaries in each flower, seeds in each ovary)
FACTS = {
    'simple': (1, 1, 1),
    'aggregate': (1, 10, 1),
    'multiple': (10, 1, 1),
    'pod': (1, 1, 5),
}
WANTED = {
    'group': lambda f: f[0] == 1 and f[1] > 1,
    'many': lambda f: f[0] > 1,
    'one_seed': lambda f: f == (1, 1, 1),
    'pod': lambda f: f[:2] == (1, 1) and f[2] > 1,
}


def solve(case='group', parts=('simple', 'aggregate', 'multiple', 'pod')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='group', parts=('simple', 'aggregate', 'multiple', 'pod')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def kind(flowers, ovaries):
    if flowers > 1:
        return "multiple"
    return "aggregate" if ovaries > 1 else "simple"


def paper():
    """The fruit of one flower with ten ovaries of one ovule each."""
    assert all(kind(*FACTS[name][:2]) == ("simple" if name == "pod" else name) for name in FACTS)
    options = {"ก": ("simple", 10), "ข": ("aggregate", 1), "ค": ("multiple", 1), "ง": ("simple", 1)}
    return [mark for mark, said in options.items() if said == (kind(1, 10), 1)]


PARAMS = {"case": 'group', "parts": ('simple', 'aggregate', 'multiple', 'pod')}
VARIANTS = [{"case": c, "parts": ('multiple', 'simple', 'pod', 'aggregate')} for c in PICTURE if c != 'group']
ANSWER = solve(**PARAMS)
