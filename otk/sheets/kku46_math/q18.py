"""ข้อ 18 — Prae counts 3 and Bo 4 in turn, a cycle of 7: Prae has residues 1-3, Bo 4-6 and 0. 809 ≡ 4, 822 ≡ 3, 852 ≡ 5 and
865 ≡ 4, so only "Bo counts 865" holds (option 4).

The answer is the true option. ``solve`` uses residues; ``check`` counts aloud."""

PARAMS = {'claims': (('Prae', 809), ('Bo', 822), ('Prae', 852), ('Bo', 865)), 'turns': (3, 4)}
ANSWER = 4
VARIANTS = [{'turns': (3, 5)}, {'claims': (('Prae', 808), ('Bo', 822), ('Prae', 852), ('Bo', 866))}, {'turns': (2, 4)}]


def solve(claims=(('Prae', 809), ('Bo', 822), ('Prae', 852), ('Bo', 865)), turns=(3, 4)):
    cyc = sum(turns)
    who = lambda n: "Prae" if (n - 1) % cyc < turns[0] else "Bo"
    hits = [i + 1 for i, (w, n) in enumerate(claims) if who(n) == w]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def check(claims=(('Prae', 809), ('Bo', 822), ('Prae', 852), ('Bo', 865)), turns=(3, 4)):
    said, n, k = {}, 1, 0
    top = max(c[1] for c in claims)
    while n <= top:
        for _ in range(turns[k]):
            said[n] = ("Prae", "Bo")[k]
            n += 1
        k = 1 - k
    hits = [i + 1 for i, (w, m) in enumerate(claims) if said[m] == w]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)
