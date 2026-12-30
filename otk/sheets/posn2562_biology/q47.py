"""Q47: the body sets blood volume and pressure through sodium (ค)."""

PICTURE = {
    'adrenal': 'adrenal',
    'kidney': 'kidney',
    'liver': 'liver',
    'vessel': 'vessel',
}
# organ: its part when blood pressure falls
FACTS = {
    'liver': 'keeps sending out the raw protein',
    'kidney': 'sends renin when pressure falls',
    'adrenal': 'sends aldosterone',
    'vessel': 'narrows and lifts the pressure',
}
WANTED = {
    'adrenal': lambda f: "aldosterone" in f,
    'kidney': lambda f: "renin" in f,
    'liver': lambda f: "raw" in f,
    'vessel': lambda f: "narrows" in f,
}


def solve(case='adrenal', parts=('liver', 'kidney', 'adrenal', 'vessel')):
    return parts.index(PICTURE[case]) + 1


def check(case='adrenal', parts=('liver', 'kidney', 'adrenal', 'vessel')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The ion that aldosterone saves and water follows."""
    saved = {"aldosterone": "sodium"}
    assert "aldosterone" in FACTS["adrenal"]
    options = {"ก": "potassium", "ข": "hydrogencarbonate", "ค": "sodium", "ง": "chloride"}
    return [mark for mark, ion in options.items() if ion == saved["aldosterone"]]


PARAMS = {"case": 'adrenal', "parts": ('liver', 'kidney', 'adrenal', 'vessel')}
VARIANTS = [{"case": c, "parts": ('adrenal', 'liver', 'vessel', 'kidney')} for c in PICTURE if c != 'adrenal']
ANSWER = solve(**PARAMS)
