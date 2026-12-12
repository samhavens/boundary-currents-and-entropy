# /// script
# dependencies = ["sympy"]
# ///
import sympy as s

x, u = s.symbols("x u")


def Q(n, b):
    m = s.diag(*range(n - 1, -n, -2))
    e = s.zeros(n)
    for i in range(1, n):
        e[i - 1, i] = i
        e[i, i - 1] = n - i
    B = [s.Rational(i * i * (n * n - i * i), 4 * i * i - 1) for i in range(8)]

    def p(A):
        a = s.eye(n)
        d = A
        for i in range(1, 7):
            a, d = d, A * d - B[i] * a
            if i == 4:
                g = d
        return (g, d)

    g, d = p(m)
    h = (m**3 - (B[1] + B[2]) * m).diagonal()
    out = []
    for z, w in [
        (0, 1),
        (s.Rational(8, 17), s.Rational(15, 17)),
        (s.Rational(15, 17), s.Rational(8, 17)),
        (s.Rational(3, 5), s.Rational(4, 5)),
        (s.Rational(4, 5), s.Rational(3, 5)),
        (s.Rational(5, 13), s.Rational(12, 13)),
        (s.Rational(12, 13), s.Rational(5, 13)),
    ]:
        g, d = p(z * m + w * e)
        Y = d + b * g
        out.append(
            (
                z * z,
                sum(
                    (h[i] - h[j]) * Y[i, j] * Y[j, i]
                    for i in range(n)
                    for j in range(i + 1, n)
                )
                / w**2,
            )
        )
    return s.interpolate(out, u)


def check(P):
    for n in (1, 2, 4, 8, 16, 32, 64):
        if all(
            all(
                v >= 0
                for v in s.Poly(
                    sum(
                        P.coeff(u, i)
                        * (j + (j + 1) * u) ** i
                        * (1 + u) ** (6 - i)
                        * n ** (6 - i)
                        for i in range(7)
                    ),
                    u,
                    x,
                ).coeffs()
            )
            for j in range(n)
        ):
            print("pass", n)
            return
    print("fail")


L = [Q(i, s.Rational(-i * i, 2)) for i in range(1, 19)]
P = sum(
    s.interpolate([(i + 1, v.coeff(u, j)) for i, v in enumerate(L)], x) * u**j
    for j in range(7)
)
for j in range(7):
    print(s.factor(P.coeff(u, j)))
check(s.expand(P.subs(x, x + 8)))
