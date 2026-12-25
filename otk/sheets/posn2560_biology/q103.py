"""Q103: which air pollutant binds haemoglobin so well that the body may run short of oxygen?
Carbon monoxide (ข). It takes the same iron as oxygen and holds on over 200 times as tightly."""

STATE = {"blocks oxygen": "monoxide",
         "leaving the lungs": "oxygen",
         "carried on the protein": "dioxide",
         "nothing bound": "empty"}
# state: (atoms in one bound molecule, bound to the iron?)
FACTS = {"oxygen": ("OO", True), "monoxide": ("CO", True), "dioxide": ("OCO", False), "empty": ("", False)}


def solve(case="blocks oxygen", parts=("oxygen", "monoxide", "dioxide", "empty")):
    return "ABCD"[parts.index(STATE[case])]


def check(case="blocks oxygen", parts=("oxygen", "monoxide", "dioxide", "empty")):
    wanted = {"blocks oxygen": lambda f: f[1] and "C" in f[0],
              "leaving the lungs": lambda f: f == ("OO", True),
              "carried on the protein": lambda f: f[0] and not f[1],
              "nothing bound": lambda f: not f[0]}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "blocks oxygen", "parts": ("oxygen", "monoxide", "dioxide", "empty")}
VARIANTS = [{"case": c, "parts": ("dioxide", "oxygen", "empty", "monoxide")}
            for c in STATE if c != "blocks oxygen"]
ANSWER = solve(**PARAMS)
