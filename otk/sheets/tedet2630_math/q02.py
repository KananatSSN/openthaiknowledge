"""ข้อ 2 — The third tank is wider and as full as the first. The answer is the option number.

``check`` pours the water out in small parts; w lists the widths and h the heights of the water."""
PARAMS = {'w': (63, 63, 82), 'h': (38, 27, 39), 'o': ('123', '132', '312', '321', '231')}
ANSWER = 3
VARIANTS = [{'w': (63, 95, 82), 'h': (38, 39, 39), 'o': ('123', '132', '312', '321', '231')}]


def solve(w=(63, 63, 82), h=(38, 27, 39), o=('123', '132', '312', '321', '231')):
    v = [a * b for a, b in zip(w, h)]
    return o.index(''.join(sorted('123', key=lambda k: -v[int(k) - 1]))) + 1


def check(w=(63, 63, 82), h=(38, 27, 39), o=('123', '132', '312', '321', '231')):
    left = {k: a * b for k, a, b in zip('123', w, h)}
    order = ''
    while left:
        for k in list(left):
            left[k] -= 1
            if left[k] == 0:
                order = k + order
                del left[k]
    return o.index(order) + 1

