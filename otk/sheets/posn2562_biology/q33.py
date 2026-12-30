"""Q33: messengers are stored in the sender's vesicles, not the receiver's (ข is false)."""

PICTURE = {
    'cut': 'cut',
    'back': 'back',
    'glia': 'glia',
    'stuck': 'stuck',
}
# picture: how the messenger leaves the gap
FACTS = {
    'cut': 'an enzyme cuts it up',
    'back': 'the sender takes it back',
    'glia': 'a helper cell takes it in',
    'stuck': 'it stays and keeps acting',
}
WANTED = {
    'cut': lambda f: "enzyme" in f,
    'back': lambda f: "sender" in f,
    'glia': lambda f: "helper" in f,
    'stuck': lambda f: "stays" in f,
}


def solve(case='cut', parts=('cut', 'back', 'glia', 'stuck')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cut', parts=('cut', 'back', 'glia', 'stuck')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Where vesicles of messenger sit in a chemical synapse."""
    vesicles_in = "sender"
    claims = {"ก": vesicles_in == "sender", "ข": vesicles_in == "receiver", "ง": "cuts" in FACTS["cut"]}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'cut', "parts": ('cut', 'back', 'glia', 'stuck')}
VARIANTS = [{"case": c, "parts": ('glia', 'cut', 'stuck', 'back')} for c in PICTURE if c != 'cut']
ANSWER = solve(**PARAMS)
