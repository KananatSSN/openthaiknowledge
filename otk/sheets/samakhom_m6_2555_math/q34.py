"""ข้อ 34 — for n < 2²⁵⁵⁶ the sum is n less the number of 1s in base 2, so n is a power of 2: 2⁰ to 2²⁵⁵⁵, 2556 numbers.

``terms`` is the 2555. ``check`` finds what each binary place loses in the sum, and for few terms also tries every n."""
PARAMS = {'terms': 2555}
ANSWER = 2556
VARIANTS = [{'terms': 3}, {'terms': 6}, {'terms': 8}]


def solve(terms):
    return terms + 1


def check(terms):
    # the places 2^i add up without carrying, and each one loses at least 1; the total loss must be 1
    count, part = 0, 0
    for i in range(terms + 6):
        if i:
            part = 2 * part + (i <= terms)                # Σ 2^(i − j) for j up to min(i, terms)
        loss = 2 ** i - part
        assert loss >= 1
        count += loss == 1
    if terms <= 8:
        assert count == sum(sum(n >> j for j in range(1, terms + 1)) == n - 1 for n in range(1, 2 ** (terms + 3)))
    return count
