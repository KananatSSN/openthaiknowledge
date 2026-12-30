"""ข้อ 25 — FKDPSLRQ is CHAMPION: 2, 7, 0, 12, 15, 8, 14, 13, so q = 270121581413 and the last five digits are 81413.

``check`` encodes the plain text again; word is the cipher text."""
PARAMS = {'word': 'FKDPSLRQ'}
ANSWER = 81413
VARIANTS = [{'word': 'EDQJNRN'}]


def solve(word='FKDPSLRQ'):
    return int(''.join(str((ord(c) - 68) % 26) for c in word)) % 10 ** 5


def check(word='FKDPSLRQ'):
    plain = ''
    for c in word:
        plain += next(p for p in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' if chr((ord(p) - 65 + 3) % 26 + 65) == c)
    q = 0
    for c in plain:
        k = ord(c) - 65
        q = q * (100 if k > 9 else 10) + k
    return int(str(q)[-5:])

