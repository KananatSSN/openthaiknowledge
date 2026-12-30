"""ข้อ 7 — Picture A is open, so it is no polygon. The answer is the option number.

``check`` tests the statements one by one; p tells for A, B and C whether the picture is closed and whether it has only straight parts."""
PARAMS = {'p': ((False, True), (True, False), (True, True))}
ANSWER = 3
VARIANTS = [{'p': ((False, True), (True, True), (True, True))}]


def solve(p=((False, True), (True, False), (True, True))):
    polygon = [closed and straight for closed, straight in p]
    true = (not p[0][0], not p[1][1], polygon[0] and polygon[2], not polygon[1], polygon[2])
    return true.index(False) + 1


def check(p=((False, True), (True, False), (True, True))):
    a, b, c = p
    wrong = []
    if a[0]:
        wrong.append(1)
    if b[1]:
        wrong.append(2)
    if False in a + c:
        wrong.append(3)
    if all(b):
        wrong.append(4)
    if not all(c):
        wrong.append(5)
    return min(wrong)

