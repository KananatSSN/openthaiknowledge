"""ข้อ 10 — The car stops one cell to the right of the start and one up. The answer is the option number.

``check`` adds up the moves; w is the list of buttons."""
PARAMS = {'w': 'RUURDLDRLU'}
ANSWER = 3
VARIANTS = [{'w': 'RUURDLDRLR'}]


def solve(w='RUURDLDRLU'):
    x, y = 2, 1
    for ch in w:
        x += (ch == 'R') - (ch == 'L')
        y += (ch == 'U') - (ch == 'D')
    places = ((3, 3), (2, 2), (3, 2), (4, 2), (3, 1))
    return places.index((x, y)) + 1 if (x, y) in places else 0


def check(w='RUURDLDRLU'):
    side = w.count('R') - w.count('L')
    up = w.count('U') - w.count('D')
    places = {(1, 2): 1, (0, 1): 2, (1, 1): 3, (2, 1): 4, (1, 0): 5}
    return places.get((side, up), 0)

