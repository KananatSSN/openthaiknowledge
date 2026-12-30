"""ข้อ 23 — The code numbers are 5, 17, 16, 22, 7, 21, 22 with the digits 1, 2, 5, 6, 7.

``check`` first writes the cipher text; word is the word."""
PARAMS = {'word': 'CONTEST'}
ANSWER = 5
VARIANTS = [{'word': 'THAI'}]


def solve(word='CONTEST'):
    return len(set(''.join(str((ord(c) - 65 + 3) % 26) for c in word)))


def check(word='CONTEST'):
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

