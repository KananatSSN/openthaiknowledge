"""ข้อ 15 — The animals repeat after four pictures and the numbers after three. The answer is the option number.

``check`` compares with other cells; t is the table and o the options."""
PARAMS = {'t': 'H2 R1 M3 B2 H1 R3 M2 B1 H3 R2 M1 B3 .. R1 M3', 'o': ('H2', 'H1', 'M2', 'B2', 'R3')}
ANSWER = 1
VARIANTS = [{'t': 'H2 R1 M3 B2 .. R3 M2 B1 H3 R2 M1 B3 H2 R1 M3', 'o': ('H2', 'H1', 'M2', 'B2', 'R3')}]


def solve(t='H2 R1 M3 B2 H1 R3 M2 B1 H3 R2 M1 B3 .. R1 M3', o=('H2', 'H1', 'M2', 'B2', 'R3')):
    k = t.split().index('..')
    return o.index('HRMB'[k % 4] + '213'[k % 3]) + 1


def check(t='H2 R1 M3 B2 H1 R3 M2 B1 H3 R2 M1 B3 .. R1 M3', o=('H2', 'H1', 'M2', 'B2', 'R3')):
    row = t.split()
    k = row.index('..')
    animal = {w[0] for j, w in enumerate(row) if j != k and (j - k) % 4 == 0}
    number = {w[1] for j, w in enumerate(row) if j != k and (j - k) % 3 == 0}
    assert len(animal) == len(number) == 1
    return o.index(animal.pop() + number.pop()) + 1

