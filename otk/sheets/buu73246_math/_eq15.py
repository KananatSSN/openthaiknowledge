"""(2x²y − 2xy² + ky)dx + (x − 2y)dy = 0 of ข้อ 15–16 (k = 1), and a finite-difference exactness test (optionally
after multiplying by μ)."""


def mn(k):
    return (lambda x, y: 2 * x * x * y - 2 * x * y * y + k * y), (lambda x, y: x - 2 * y)


def exact(m, n, mu=lambda x, y: 1.0):
    h = 1e-6
    return all(abs((mu(x, y + h) * m(x, y + h) - mu(x, y - h) * m(x, y - h)) / (2 * h)
                   - (mu(x + h, y) * n(x + h, y) - mu(x - h, y) * n(x - h, y)) / (2 * h)) < 1e-5 * max(1.0, abs(mu(x, y)))
               for x, y in ((0.7, 0.3), (1.1, -0.8), (0.4, 1.1)))

