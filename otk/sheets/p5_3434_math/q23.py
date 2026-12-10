"""ข้อ 23 — "ASMOPSSTHAILAND" has 15 letters and 2022 = 15 × 134 + 12, so the 2022nd letter is the 12th, L (option 4).

The answer is the n-th letter of the word repeated. ``check`` builds the repeated text."""

PARAMS = {'word': 'ASMOPSSTHAILAND', 'n': 2022}
ANSWER = "L"
VARIANTS = [{'n': 2025}, {'n': 2031}, {'word': 'THAILAND', 'n': 100}]


def solve(word='ASMOPSSTHAILAND', n=2022):
    return word[(n - 1) % len(word)]


def check(word='ASMOPSSTHAILAND', n=2022):
    s = word * (n // len(word) + 1)
    return s[n - 1]
