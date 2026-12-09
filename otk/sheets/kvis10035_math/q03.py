"""ข้อ 3 — a die with faces AB, AB, AA, BA, BB, BA rolled 3 times, the faces written in a row: 42 of the 6³ ordered rolls contain ABAA
(12 with it at letters 1–4, 18 at 2–5, 12 at 3–6; no two can happen together).

The answer is the count of rolls (faces told apart, as the die has two AB and two BA faces). ``solve`` runs a pattern-matching automaton
over the faces' letters; ``check`` lists all rolls and searches each string.
"""

from itertools import product

PARAMS = {"faces": ("AB", "AB", "AA", "BA", "BB", "BA"), "pattern": "ABAA", "rolls": 3}
ANSWER = 42
VARIANTS = [{"pattern": "BBB"}, {"rolls": 4}, {"pattern": "AB", "rolls": 2}]
NOTE = "Counted over the 216 ordered rolls of the six faces; merging faces with the same label would give 12 distinct strings."


def solve(faces=("AB", "AB", "AA", "BA", "BB", "BA"), pattern="ABAA", rolls=3):
    m = len(pattern)

    def step(state, ch):
        s = pattern[:state] + ch
        while s and not pattern.startswith(s):
            s = s[1:]
        return len(s)

    counts = {0: 1}
    for _ in range(rolls):
        nxt = {}
        for state, c in counts.items():
            for f in faces:
                s = state
                for ch in f:
                    s = m if s == m else step(s, ch)
                nxt[s] = nxt.get(s, 0) + c
        counts = nxt
    return counts.get(m, 0)


def check(faces=("AB", "AB", "AA", "BA", "BB", "BA"), pattern="ABAA", rolls=3):
    return sum(1 for r in product(faces, repeat=rolls) if pattern in "".join(r))
