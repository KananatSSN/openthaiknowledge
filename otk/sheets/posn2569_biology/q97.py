"""Q97: C is a bird's embryo at the gastrula stage, with cells going in at the primitive streak (ก). A and B come from eggs
with little and moderate yolk, and B, an amphibian, has no amnion and no primitive streak."""

PICTURE = {
    'bird': 'bird',
    'urchin': 'urchin',
    'frog': 'frog',
    'mammal': 'mammal',
}
# animal: (yolk, how cells go in or where it grows)
FACTS = {
    'urchin': ('little', 'the wall folds in as a tube'),
    'frog': ('some, at one end', 'round a yolk plug'),
    'bird': ('very much', 'through a primitive streak on the yolk'),
    'mammal': ('almost none', 'embryo in the womb, inside a layer that feeds it'),
}
WANTED = {
    'bird': lambda f: f[0] == "very much",
    'urchin': lambda f: "tube" in f[1],
    'frog': lambda f: "plug" in f[1],
    'mammal': lambda f: "womb" in f[1],
}


def solve(case='bird', parts=('urchin', 'frog', 'bird', 'mammal')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='bird', parts=('urchin', 'frog', 'bird', 'mammal')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'bird', "parts": ('urchin', 'frog', 'bird', 'mammal')}
VARIANTS = [{"case": c, "parts": ('bird', 'urchin', 'mammal', 'frog')} for c in PICTURE if c != 'bird']
ANSWER = solve(**PARAMS)
