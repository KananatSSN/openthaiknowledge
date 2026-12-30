"""ข้อ 8 — 5/111 = 0.045045…, so 0, 4, 5. The answer is the option number.

``check`` finds the period from the 999; n is the 5."""
PARAMS = {'n': 5}
ANSWER = 4
VARIANTS = [{'n': 15}]


def solve(n=5):
    notes = dict(zip('1234567890', ['do', 're', 'mi', 'fa', 'sol', 'la', 'ti', 'do', 're', 'mi']))
    o = ['do re', 'mi sol', 'do mi sol', 'mi fa sol', 'mi fa ti']
    digits, r = '', n
    while True:
        d, r = divmod(10 * r, 111)
        digits += str(d)
        if r == n:
            break
    return o.index(' '.join(notes[d] for d in digits)) + 1


def check(n=5):
    scale = 'mi do re mi fa sol la ti do re'.split()   # the note of 0 first
    o = (('do', 're'), ('mi', 'sol'), ('do', 'mi', 'sol'), ('mi', 'fa', 'sol'), ('mi', 'fa', 'ti'))
    block = f'{9 * n:03d}'                       # n/111 = 9n/999
    played = tuple(scale[int(d)] for d in block)
    return next(k for k, v in enumerate(o, 1) if v == played)

