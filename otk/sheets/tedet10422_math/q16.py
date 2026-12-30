"""ข้อ 16 — 62 − 29.

``check`` turns the seven strokes of each digit; n is the number."""
PARAMS = {'n': 62}
ANSWER = 33
VARIANTS = [{'n': 68}]


def solve(n=62):
    turn = {'0': '0', '1': '1', '2': '2', '5': '5', '6': '9', '8': '8', '9': '6'}
    return abs(n - int(''.join(turn[c] for c in reversed(str(n)))))


def check(n=62):
    # strokes: top, upper left, upper right, middle, lower left, lower right, bottom
    digits = {'1110111': 0, '0010010': 1, '1011101': 2, '1011011': 3, '0111010': 4, '1101011': 5, '1101111': 6, '1010010': 7, '1111111': 8, '1111011': 9}
    lines = {v: k for k, v in digits.items()}
    turned = 0
    for c in str(n)[::-1]:
        turned = 10 * turned + digits[lines[int(c)][::-1]]
    return max(n, turned) - min(n, turned)

