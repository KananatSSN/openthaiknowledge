"""ข้อ 27 — Six mirrors turn the picture over an even number of times, so the word stays as it is. The answer is the option number.

``check`` turns a picture of the letter E over mirror by mirror; n is the number of mirrors."""
PARAMS = {'n': 6}
ANSWER = 4
VARIANTS = [{'n': 5}]


def solve(n=6):
    return 4 if n % 2 == 0 else 2


def check(n=6):
    letters = {'T': ('111', '010', '010'), 'E': ('111', '110', '111'), 'S': ('011', '010', '110')}
    word = [' '.join(letters[x][r] for x in 'TEST') for r in range(3)]
    flip = [r[::-1] for r in word]
    own = [' '.join(p[::-1] for p in r.split()) for r in word]
    options = [word[::-1], flip, flip[::-1], word, own[::-1]]
    seen = word                               # light can go back the same way, so start from what is read
    for _ in range(n):
        seen = [r[::-1] for r in seen]
    return options.index(seen) + 1

