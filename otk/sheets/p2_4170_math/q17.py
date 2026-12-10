"""ข้อ 17 — the strip repeats white, white, black, black, so the blanks are white (position 2) and black (position 7) (option 3).

None marks a blank. The answer is the tuple of colours for the blanks. ``solve`` finds the shortest block that fits every shown colour; ``check`` tries each option pair and keeps the one that makes the strip repeat."""

PARAMS = {'seq': ['ขาว', None, 'ดำ', 'ดำ', 'ขาว', 'ขาว', None, 'ดำ', 'ขาว', 'ขาว'], 'opts': [('ขาว', 'ขาว'), ('ดำ', 'ขาว'), ('ขาว', 'ดำ')]}
ANSWER = ("ขาว", "ดำ")
VARIANTS = [{'seq': ['ขาว', None, 'ดำ', 'ขาว', 'ขาว', 'ดำ', None, 'ขาว', 'ดำ', 'ขาว']}, {'seq': ['ขาว', None, 'ขาว', 'ดำ', 'ขาว', 'ดำ', None, 'ดำ']}, {'seq': ['ขาว', 'ดำ', None, 'ดำ', 'ขาว', None]}]


def solve(seq=['ขาว', None, 'ดำ', 'ดำ', 'ขาว', 'ขาว', None, 'ดำ', 'ขาว', 'ขาว'], opts=[('ขาว', 'ขาว'), ('ดำ', 'ขาว'), ('ขาว', 'ดำ')]):
    for p in range(1, len(seq)):
        block = [None] * p
        ok = True
        for i, c in enumerate(seq):
            if c is None:
                continue
            if block[i % p] is None:
                block[i % p] = c
            elif block[i % p] != c:
                ok = False
                break
        if ok and None not in block:
            return tuple(block[i % p] for i, c in enumerate(seq) if c is None)
    return None


def check(seq=['ขาว', None, 'ดำ', 'ดำ', 'ขาว', 'ขาว', None, 'ดำ', 'ขาว', 'ขาว'], opts=[('ขาว', 'ขาว'), ('ดำ', 'ขาว'), ('ขาว', 'ดำ')]):
    hits = []
    for pair in opts:
        it = iter(pair)
        full = [c if c is not None else next(it) for c in seq]
        if any(all(full[i] == full[i % p] for i in range(len(full))) for p in range(1, len(full) // 2 + 1)):
            hits.append(pair)
    return hits[0] if len(hits) == 1 else None
