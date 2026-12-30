"""ข้อ 2 — 1 kg and 50 g.

``check`` adds with carrying; s is the salt."""
PARAMS = {'s': 200}
ANSWER = 51
VARIANTS = [{'s': 250}]


def solve(s=200):
    return sum(divmod(850 + s, 1000))


def check(s=200):
    kilos, grams = 0, 850
    for _ in range(s):
        grams += 1
        if grams == 1000:
            kilos, grams = kilos + 1, 0
    return kilos + grams

