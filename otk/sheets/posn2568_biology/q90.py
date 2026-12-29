"""Q90: a bee's tracheae carry oxygen to its cells, not its blood (ก)."""

PICTURE = {
    'tubes': 'bee',
    'copper': 'snail',
    'loose': 'earthworm',
    'packed': 'fish',
}
# animal: (oxygen carried by, where the pigment is)
FACTS = {
    'bee': ('air tubes', 'none'),
    'snail': ('haemocyanin', 'plasma'),
    'earthworm': ('haemoglobin', 'plasma'),
    'fish': ('haemoglobin', 'red cells'),
}
WANTED = {
    'tubes': lambda f: f[0] == "air tubes",
    'copper': lambda f: f[0] == "haemocyanin",
    'loose': lambda f: f == ("haemoglobin", "plasma"),
    'packed': lambda f: f[1] == "red cells",
}


def solve(case='tubes', parts=('bee', 'snail', 'earthworm', 'fish')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='tubes', parts=('bee', 'snail', 'earthworm', 'fish')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'tubes', "parts": ('bee', 'snail', 'earthworm', 'fish')}
VARIANTS = [{"case": c, "parts": ('earthworm', 'bee', 'fish', 'snail')} for c in PICTURE if c != 'tubes']
ANSWER = solve(**PARAMS)
