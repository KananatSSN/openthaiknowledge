"""ข้อ 23 — The code numbers are 11, 16, 22, 7, 20, 16, 3, 22, 11, 17, 16, 3, 14 with the digits 0, 1, 2, 3, 4, 6, 7.

``check`` first writes the cipher text; word is the word."""
PARAMS = {'word': 'INTERNATIONAL'}
ANSWER = 7
VARIANTS = [{'word': 'THAI'}]


def solve(word='INTERNATIONAL'):
    return len(set(''.join(str((ord(c) - 65 + 3) % 26) for c in word)))


def check(word='INTERNATIONAL'):
    abc = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    cipher = ''.join((abc + abc[:3])[abc.index(c) + 3] for c in word)
    p, count = int(''.join(str(abc.index(c)) for c in cipher)), 0
    for d in range(10):
        n = p
        while n:
            if n % 10 == d:
                count += 1
                break
            n //= 10
    return count
