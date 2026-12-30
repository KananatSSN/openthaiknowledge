"""Q46: reptile skin is covered in keratin, not cutin (ค), and frogs join eggs and sperm outside (ง): both false."""

PICTURE = {
    'lizard': 'lizard',
    'frog': 'frog',
    'bird': 'bird',
    'mammal': 'mammal',
}
# skin: its mark
FACTS = {
    'frog': 'thin wet skin full of slime glands',
    'lizard': 'dry overlapping horny scales',
    'bird': 'feathers',
    'mammal': 'hairs with oil and sweat glands',
}
WANTED = {
    'lizard': lambda f: "scales" in f,
    'frog': lambda f: "slime" in f,
    'bird': lambda f: "feathers" in f,
    'mammal': lambda f: "hairs" in f,
}


def solve(case='lizard', parts=('frog', 'lizard', 'bird', 'mammal')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='lizard', parts=('frog', 'lizard', 'bird', 'mammal')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims about animals."""
    claims = {"ก": True,                                    # acorn worms have no backbone
              "ข": True, "ค": "horny" not in FACTS["lizard"],  # horn is keratin; cutin coats plants
              "ง": False}                                   # frogs meet outside the body
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'lizard', "parts": ('frog', 'lizard', 'bird', 'mammal')}
VARIANTS = [{"case": c, "parts": ('bird', 'frog', 'mammal', 'lizard')} for c in PICTURE if c != 'lizard']
ANSWER = solve(**PARAMS)
