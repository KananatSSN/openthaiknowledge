"""ข้อ 25 — FKDPSLRQ is CHAMPION: 2, 7, 0, 12, 15, 8, 14, 13, so q = 270121581413 = 2.7… · 10¹¹.

``check`` counts the digits of the code numbers; word is the cipher text."""
PARAMS = {'word': 'FKDPSLRQ'}
ANSWER = 11
VARIANTS = [{'word': 'EDQJNRN'}]


def solve(word='FKDPSLRQ'):
    return len(str(int(''.join(str((ord(c) - 68) % 26) for c in word)))) - 1


def check(word='FKDPSLRQ'):
    q = 0
    for c in word:
        k = next(k for k in range(26) if chr((k + 3) % 26 + 65) == c)
        q = q * (100 if k > 9 else 10) + k
    n = 0
    while q >= 10:
        q, n = q // 10, n + 1
    return n

