"""ข้อ 25 — FKDPSLRQ is CHAMPION: 2, 7, 0, 12, 15, 8, 14, 13 with the digit sum 35.

``check`` encodes the plain text again; word is the cipher text."""
PARAMS = {'word': 'FKDPSLRQ'}
ANSWER = 35
VARIANTS = [{'word': 'EDQJNRN'}]


def solve(word='FKDPSLRQ'):
    return sum(sum(divmod((ord(c) - 68) % 26, 10)) for c in word)


def check(word='FKDPSLRQ'):
    plain = ''
    for c in word:
        plain += next(p for p in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' if chr((ord(p) - 65 + 3) % 26 + 65) == c)
    n, total = int('1' + ''.join(str(ord(c) - 65) for c in plain)), -1
    while n:
        total += n % 10
        n //= 10
    return total
