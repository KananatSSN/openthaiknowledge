"""ข้อ 23 — The code numbers are 15, 3, 22, 10, 7, 15, 3, 22, 11, 5, 21 with the digits 0, 1, 2, 3, 5, 7.

``check`` first writes the cipher text; word is the word."""
PARAMS = {'word': 'MATHEMATICS'}
ANSWER = 6
VARIANTS = [{'word': 'THAI'}]


def solve(word='MATHEMATICS'):
    return len(set(''.join(str((ord(c) - 65 + 3) % 26) for c in word)))


def check(word='MATHEMATICS'):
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

