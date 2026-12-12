# /// script
# dependencies = ["sympy"]
# ///
import sympy as s
from math import comb


def sym4(M):
    a, b = M.row(0)
    c, d = M.row(1)
    return s.Matrix(
        [
            [
                sum(
                    comb(4 - j, i - q)
                    * comb(j, q)
                    * a ** (4 - j - i + q)
                    * c ** (i - q)
                    * b ** (j - q)
                    * d**q
                    for q in range(max(0, i + j - 4), min(i, j) + 1)
                )
                for j in range(5)
            ]
            for i in range(5)
        ]
    )


D = s.Matrix(
    [
        [-2, 0, -1, 0, 0],
        [0, 1, 0, -2, 0],
        [-6, 0, 2, 0, -6],
        [0, -2, 0, 1, 0],
        [0, 0, -1, 0, -2],
    ]
)


def quad(p, q):
    M = s.Matrix(
        [
            [s.cos(p * s.pi / 6), s.cos(q * s.pi / 6)],
            [s.sin(p * s.pi / 6), s.sin(q * s.pi / 6)],
        ]
    )
    G = sym4(M)
    A = G.inv() * D * G
    V = lambda k: s.trace(A[:k, k:] * A[k:, :k])
    return s.simplify((2 * V(2) - 3 * V(1)))


actual = s.Matrix([[quad(i, j) for j in (1, 3, 5)] for i in (0, 2, 4)])
a, b = s.Rational(6353, 4), s.Rational(10049, 1024)
assert actual == s.Matrix([[1280, 2, 1280], [a, 1280, b], [b, 1280, a]])
print(actual)
