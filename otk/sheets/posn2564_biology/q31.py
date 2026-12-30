"""Q31: with acetylcholinesterase blocked, acetylcholine stays and the signal goes on (ค)."""

PICTURE = {
    'stays': 'no_enzyme',
    'blocked': 'plugged',
    'silent': 'silent',
    'normal': 'normal',
}
# synapse: what happens there
FACTS = {
    'normal': 'an enzyme clears the transmitter',
    'no_enzyme': 'the transmitter stays and keeps acting',
    'plugged': 'a drug blocks the receptors',
    'silent': 'no transmitter is released',
}
WANTED = {
    'stays': lambda f: "stays" in f,
    'blocked': lambda f: "blocks" in f,
    'silent': lambda f: "no transmitter" in f,
    'normal': lambda f: "clears" in f,
}


def solve(case='stays', parts=('normal', 'no_enzyme', 'plugged', 'silent')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='stays', parts=('normal', 'no_enzyme', 'plugged', 'silent')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the four claims on transmitters."""
    vagus, gaba, before_ganglion = "slows the heart", "amino acid", "acetylcholine"
    claims = {"ก": vagus == "speeds the heart", "ข": gaba == "neuropeptide", "ค": "keeps acting" in FACTS["no_enzyme"],
              "ง": before_ganglion == "norepinephrine"}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'stays', "parts": ('normal', 'no_enzyme', 'plugged', 'silent')}
VARIANTS = [{"case": c, "parts": ('plugged', 'normal', 'silent', 'no_enzyme')} for c in PICTURE if c != 'stays']
ANSWER = solve(**PARAMS)
