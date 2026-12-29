"""Q98: insulin answers blood glucose; the other three answer hormones from another gland (ก)."""

PICTURE = {
    'sugar': 'sugar',
    'gland': 'gland',
    'nerve': 'nerve',
    'calcium': 'calcium',
}
# release: what triggers it
FACTS = {
    'sugar': 'glucose in the blood',
    'calcium': 'calcium ions in the blood',
    'gland': 'a hormone from another gland',
    'nerve': 'a nerve impulse',
}
WANTED = {
    'sugar': lambda f: "glucose" in f,
    'gland': lambda f: "another gland" in f,
    'nerve': lambda f: "nerve" in f,
    'calcium': lambda f: "calcium" in f,
}


def solve(case='sugar', parts=('sugar', 'calcium', 'gland', 'nerve')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='sugar', parts=('sugar', 'calcium', 'gland', 'nerve')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option whose trigger is of another kind from the rest."""
    trigger = {"ก": "sugar", "ข": "gland", "ค": "gland", "ง": "gland"}      # TSH, GHRH and ACTH are hormones
    return [mark for mark, part in trigger.items() if list(trigger.values()).count(part) == 1]


PARAMS = {"case": 'sugar', "parts": ('sugar', 'calcium', 'gland', 'nerve')}
VARIANTS = [{"case": c, "parts": ('gland', 'sugar', 'nerve', 'calcium')} for c in PICTURE if c != 'sugar']
ANSWER = solve(**PARAMS)
