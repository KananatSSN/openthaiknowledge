"""ข้อ 23 — Both plots start at 10, so the least scores of women and men are equal; the other four are false.

``women`` and ``men`` are (least, greatest) read from the plots. The answer lists the true options.
``check`` tests each statement on whole scores."""

PARAMS = {'women': (10, 100), 'men': (10, 90)}
ANSWER = '3'
VARIANTS = [{'men': (30, 90)}, {'women': (20, 90)}, {'women': (20, 95), 'men': (20, 95)}]


def solve(women=(10, 100), men=(10, 90)):
    true = (20 < men[0] < 40, 80 < women[1] < 100, women[0] == men[0], women[1] == men[1], women[0] == 20)
    return ', '.join(str(i) for i, t in enumerate(true, 1) if t)


def check(women=(10, 100), men=(10, 90)):
    left = {1, 2, 3, 4, 5}
    if men[0] not in range(21, 40):
        left.discard(1)
    if women[1] not in range(81, 100):
        left.discard(2)
    if women[0] - men[0]:
        left.discard(3)
    if women[1] - men[1]:
        left.discard(4)
    if women[0] - 20:
        left.discard(5)
    return ', '.join(map(str, sorted(left)))
