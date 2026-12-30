"""ข้อ 21 — N = 16k(k + 1)(k + 2)(k + 3) with k = 5j + 1 (otherwise N ends in 0): 384, 48384, … always end in 84.

``check`` tests k up to 2000; f is the number of factors."""
PARAMS = {'f': 4}
ANSWER = 8
VARIANTS = [{'f': 3}]


def solve(f=4):
    from_one = set()
    for k in range(1, 51):                                  # remainders repeat with 50
        n = 1
        for j in range(f):
            n = n * 2 * (k + j) % 100
        if n % 10 == 4:
            from_one.add(n // 10)
    return from_one.pop() if len(from_one) == 1 else 'ไม่แน่นอน'


def check(f=4):
    tens = set()
    for start in range(2, 4001, 2):
        n = 1
        for e in range(start, start + 2 * f, 2):
            n *= e
        if str(n)[-1] == '4':
            tens.add(int(str(n)[-2:]) // 10)
    return min(tens) if len(tens) == 1 else 'ไม่แน่นอน'
