# /// script
# dependencies = ["sympy"]
# ///
import sympy as s
from functools import cache

x = s.symbols("x")


def setup(r):
    A = 2 * s.eye(r)
    for i in range(r - 1):
        A[i, i + 1] = A[i + 1, i] = -1
    if r == 4:
        A[2, 1] = -2
    else:
        A[-2, -1] = A[-1, -2] = 0
        A[2, -1] = A[-1, 2] = -1
    c = A.inv() * s.ones(r, 1) * 2
    W = s.diag(*c)
    D = A * W
    if r == 4:
        W = W * s.diag(1, 1, 2, 2)
    V = {}
    for a, mul, vs in D.eigenvects():
        m = int(s.sqrt(a + s.Rational(1, 4)))
        v = vs[0]
        v = s.simplify(v / s.gcd_list(list(v)))
        V[m] = v
    return V, W


@cache
def b(m, n, j):
    M, N, J = [a * (a + 1) for a in (m, n, j)]
    z = [0, s.Rational(1, M * N)]
    for k in range(1, min(m, n)):
        z.append(
            ((M + N - 2 * k * k - J) * z[k] - z[k - 1])
            / ((M - k * (k + 1)) * (N - k * (k + 1)))
        )
    return z


@cache
def dp(m, k):
    return s.diff(s.legendre(m, x), x, k)


@cache
def q(m, n, j):
    return s.Poly(
        sum(
            b(m, n, j)[k] * (1 - x * x) ** (k - 1) * dp(m, k) * dp(n, k)
            for k in range(1, min(m, n) + 1)
        ),
        x,
    )


def w(m, n, j):
    return V[m].dot(W * V[n].multiply_elementwise(V[j]))


from math import comb

for r, j, coeff in [
    (4, 5, [-94, 100]),
    (6, 5, [1, -3, 1, 5]),
    (7, 5, [182, -60, 91, 35, 24]),
    (8, 7, [536, -919, 21, -570, -5, -22]),
]:
    V, W = setup(r)
    I = [4, 7, 8, 11] if r == 6 else sorted(V)[2:]
    assert len(I) == len(coeff)
    p = sum(
        a * c * w(m, n, j) * q(m, n, j)
        for m, a in zip(I, coeff)
        for n, c in zip(I, coeff)
    )
    d = p.degree() // 2
    assert p.as_expr() == sum(p.nth(2 * k) * x ** (2 * k) for k in range(d + 1))
    B = [
        sum(p.nth(2 * k) * comb(i, k) / comb(d, k) for k in range(i + 1))
        for i in range(d + 1)
    ]

    def check(B, depth):
        if min(B) > 0:
            return depth, min(B)
        if depth >= 18:
            raise Exception
        l, u = [], []
        while B:
            l.append(B[0])
            u.append(B[-1])
            B = [(a + b) / 2 for a, b in zip(B, B[1:])]
        a, b = check(l, depth + 1)
        c, d = check(u[::-1], depth + 1)
        return max(a, c), min(b, d)

    print(r, d, check(B, 0)[0], float(check(B, 0)[1]), flush=True)
