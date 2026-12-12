# /// script
# dependencies = ["sympy"]
# ///
import sympy as S

u, n = S.symbols("u n")


def Q(m, special=False):
    out = []
    for c in [0, 1, 2, 3, 4]:
        v = 1 - c * c
        h = [m - 1 - 2 * i for i in range(m)]
        H = [5 * x**3 - (3 * m * m - 7) * x for x in h]
        N = S.diag(*[c * x for x in h])
        for i in range(m - 1):
            N[i, i + 1] = (m - 1 - i) * v
            N[i + 1, i] = i + 1
        A = N * N
        X = A * A + (-17 if special else S.Rational(17 - 3 * m * m, 2)) * A
        out.append(
            (
                v,
                sum(
                    (H[i] - H[j]) * X[i, j] * X[j, i]
                    for i in range(m)
                    for j in range(i + 1, m)
                ),
            )
        )
    return S.interpolate(out, u).expand()


print("5", -Q(5, True))
print("7", Q(7) / 240)
Qs = [Q(m) for m in range(5, 17)]
C = [
    S.factor(S.interpolate([(m, q.coeff(u, j)) for m, q in enumerate(Qs, 5)], n))
    for j in range(1, 5)
]

v = S.symbols("v")
D = [
    S.cancel(a * 1155 / (n * (n * n - 1) * (n * n - 4) * (n * n - 9)))
    .expand()
    .subs(n**2, v + 36)
    .expand()
    for a in C
]
a, b, c, d = D
print([S.expand(x) for x in [a, 3 * a + b, 3 * a + 2 * b + c, a + b + c + d]])
