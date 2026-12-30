"""Q71: a flat embryo with a streak over yolk is a bird's or mammal's, not an amphibian's (ง is false)."""

PICTURE = {
    'middle': 'middle',
    'groove': 'groove',
    'top': 'top',
    'floor': 'floor',
}
# part: what it is
FACTS = {
    'groove': 'place where cells dive in',
    'middle': 'loose cells spreading between the sheets',
    'top': 'sheet that becomes skin and nerves',
    'floor': 'sheet that lines the gut',
}
WANTED = {
    'middle': lambda f: "loose" in f,
    'groove': lambda f: "dive" in f,
    'top': lambda f: "nerves" in f,
    'floor': lambda f: "gut" in f,
}


def solve(case='middle', parts=('groove', 'middle', 'top', 'floor')):
    return parts.index(PICTURE[case]) + 1


def check(case='middle', parts=('groove', 'middle', 'top', 'floor')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims about the drawn embryo."""
    has_streak = "groove" in FACTS
    animal = "amniote" if has_streak else "amphibian"        # a frog gastrula folds in at a round mouth instead
    claims = {"ก": len(FACTS) == 4 and has_streak, "ข": animal == "amniote", "ค": "loose" in FACTS["middle"], "ง": animal == "amphibian"}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'middle', "parts": ('groove', 'middle', 'top', 'floor')}
VARIANTS = [{"case": c, "parts": ('top', 'groove', 'floor', 'middle')} for c in PICTURE if c != 'middle']
ANSWER = solve(**PARAMS)
