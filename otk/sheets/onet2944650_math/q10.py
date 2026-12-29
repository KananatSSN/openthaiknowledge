"""ข้อ 10 — All of A, with the part of B outside C.

Each picture is recorded as its shaded regions; ``check`` tests membership region by region."""
PARAMS = {'minus': True}                        # B − C, or B ∩ C
ANSWER = 5
VARIANTS = [{'minus': False}]
# regions: letters of the circles that contain them
PICTURES = ({'A', 'AB'}, {'A', 'AB', 'B'}, {'A', 'AB', 'AC', 'B'}, {'A', 'AB', 'AC', 'ABC', 'C'}, {'A', 'AB', 'AC', 'ABC', 'B'})
REGIONS = ('A', 'B', 'C', 'AB', 'AC', 'BC', 'ABC')


def solve(minus=True):
    a, b, c = ({r for r in REGIONS if x in r} for x in 'ABC')
    want = a | (b - c if minus else b & c)
    return PICTURES.index(want) + 1 if want in PICTURES else 0


def check(minus=True):
    for i, shaded in enumerate(PICTURES, 1):
        if all((r in shaded) == ('A' in r or ('B' in r and ('C' in r) != minus)) for r in REGIONS):
            return i
    return 0
