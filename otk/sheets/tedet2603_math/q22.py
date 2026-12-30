"""ข้อ 22 — B gets 1/4 and C 9/32 of the cars, so D gets 15/32.

``check`` follows the cars from crossing to crossing; n is the 512."""
PARAMS = {'n': 512}
ANSWER = 240
VARIANTS = [{'n': 1024}]


def solve(n=512):
    low, top1 = n // 2, n // 4                          # after the first street; n // 4 leave at B
    up = low // 2
    mid = up // 2
    top2 = top1 + mid
    down = top2 // 2 + mid                              # the third street
    c = (low - up + down) // 2
    return n - n // 4 - c


def check(n=512):
    # crossings: street number and L, M, T for the lower, middle and upper road
    to = {'1L': ('1T', '2L'), '1T': ('B', '2T'), '2L': ('2M', '3L'), '2M': ('2T', '3M'), '2T': ('3T',), '3T': ('4T', '3M'), '3M': ('3L',),
          '3L': ('C?',), 'C?': ('C', '4L'), '4T': ('D', '4M'), '4M': ('D', '4L'), '4L': ('D',)}
    cars = {'1L': n}
    out = {'B': 0, 'C': 0, 'D': 0}
    while cars:
        p, k = cars.popitem()
        if p in out:
            out[p] += k
            continue
        for r in to[p]:
            cars[r] = cars.get(r, 0) + k / len(to[p])
    return out['D']

