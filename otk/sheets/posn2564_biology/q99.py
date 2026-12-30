"""Q99: acid chyme entering the duodenum raises secretin in the blood (ค)."""

PICTURE = {
    'source': 'duodenum',
    'answer': 'pancreas',
    'acid': 'stomach',
    'bile': 'gallbladder',
}
# part: what it does
FACTS = {
    'stomach': 'sends sour food on',
    'duodenum': 'sends secretin when sour food comes',
    'pancreas': 'sends out bicarbonate when told',
    'gallbladder': 'squeezes out bile',
}
WANTED = {
    'source': lambda f: "secretin" in f,
    'answer': lambda f: "bicarbonate" in f,
    'acid': lambda f: "on" in f.split(),
    'bile': lambda f: "bile" in f,
}


def solve(case='source', parts=('stomach', 'duodenum', 'pancreas', 'gallbladder')):
    return parts.index(PICTURE[case]) + 1


def check(case='source', parts=('stomach', 'duodenum', 'pancreas', 'gallbladder')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The event that makes the first gut send its hormone."""
    trigger = "sour food" if "sour food" in FACTS["duodenum"] else None
    events = {"ก": "strong drink", "ข": "hurt pituitary", "ค": "sour food", "ง": "bicarbonate"}
    return [mark for mark, event in events.items() if event == trigger]


PARAMS = {"case": 'source', "parts": ('stomach', 'duodenum', 'pancreas', 'gallbladder')}
VARIANTS = [{"case": c, "parts": ('pancreas', 'stomach', 'gallbladder', 'duodenum')} for c in PICTURE if c != 'source']
ANSWER = solve(**PARAMS)
