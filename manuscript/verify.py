# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["gmpy2==2.2.1"]
# ///
"""Numerical cross-checks for The two sides of a cuff. Run with: uv run verify.py

These finite tests are neither an interval certificate nor a proof. All word
lengths come from signed SL(2,R) products, independently of chord minimization.
Each run starts from decimal strings. We compare two MPFR working precisions.

Test plan
  1. Check the two sheets, independent trace formulas and exponential tails.
  2. Construct supports from contact vectors and Farey eigenprojections.
  3. Test contacts, strict inequalities, turn penalties and binary replacement
     on exhaustive short words, all unit turns and deterministic long defects.
  4. Repeat on a fully asymmetric perturbation and replay at higher precision.
"""

from dataclasses import dataclass
from functools import cache
from itertools import product
from math import gcd
import gmpy2 as g
from gmpy2 import mpfr as F, acosh, cosh, exp, log, log1p, sinh

if not __debug__:
    raise SystemExit("Assertions must be enabled.")


# A closure test is only meaningful for a periodic word with consistent parity.
def itinerary(sheet, word):
    legs = []
    for k in word:
        legs.append((sheet, k))
        if k % 2 == 0:
            sheet = -sheet
    assert sheet == legs[0][0], (sheet, word)
    return legs


def multiply(m, n):
    a, b, c, d = m
    w, x, y, z = n
    return a * w + b * y, a * x + b * z, c * w + d * y, c * x + d * z


def trace(m):
    return m[0] + m[3]


def length(m):
    # The matrices have determinant one analytically. Recovering it by
    # subtracting two enormous entries numerically would lose precision.
    return 2 * acosh(abs(trace(m)) / 2)


@dataclass(frozen=True)
class Metric:
    h: F
    R: F
    eps: F

    @property
    def twice_b(self):
        return 2 * self.R + log1p(-exp(-2 * self.R))

    @cache
    def step(self, sheet, k):
        # Signed displacement, not absolute span. A negative odd k keeps the
        # sheet's epsilon contribution. J is the half-turn about the center.
        t = exp((self.h * k + (sheet * self.eps if k % 2 else 0)) / 2)
        c = exp(self.R)
        s = g.sqrt(c * c - 1)
        return s * t, -c / t, c * t, -s / t  # J T(displacement)

    def matrix(self, word, sheet=1):
        m = (1, 0, 0, 1)
        for parity, k in itinerary(sheet, word):
            m = multiply(m, self.step(parity, k))
        return m

    def distance(self, span):
        return 2 * acosh(exp(self.twice_b / 2) * sinh(span / 2))

    def half_alternating(self, n):
        c2 = exp(2 * self.R)
        return acosh(c2 * cosh(n * self.h) - (c2 - 1) * cosh(self.eps if n % 2 else 0))


def dot(v, w):
    return sum(x * y for x, y in zip(v, w, strict=True))


def normal(v, w, coordinate=0, sign=1):
    a, b, c = v
    x, y, z = w
    cross = b * z - c * y, c * x - a * z, a * y - b * x
    return tuple(sign * t / cross[coordinate] for t in cross)


def mechanical(n, p, d):
    return tuple(n + 2 * (((j + 1) * p) // d - (j * p) // d) for j in range(d))


# Eigenprojections for the two parents give the one-sided derivatives of
# the mean lengths. Compare their difference with the commutator formula
# without using that formula to construct the supporting normal.
def derivatives(metric, n, p, d):
    left = next(i for i in range(1, d) if (p * i) % d == 1)
    w = mechanical(n, p, d)
    W = metric.matrix(w)
    U, V = metric.matrix(w[:left]), metric.matrix(w[left:])
    ell = length(W)
    lam = exp(ell / 2) * g.sign(trace(W))

    def diagonal(m):
        return (trace(multiply(W, m)) - trace(m) / lam) / (lam - 1 / lam)

    minus = left * ell - 2 * d * log(abs(diagonal(U)))
    plus = 2 * d * log(abs(diagonal(V))) - (d - left) * ell
    jump = 2 * d * log1p(-((exp(metric.R) * sinh(metric.h) / sinh(ell / 2)) ** 2))
    assert abs((plus - minus) / jump - 1) < F("1e-45"), (metric, n, p, d)
    return minus, plus


def rational_normal(metrics, n, p, d):
    w = mechanical(n, p, d)
    v = tuple(length(i.matrix(w)) for i in metrics)
    minus, plus = zip(*(derivatives(i, n, p, d) for i in metrics))
    mean = tuple(x / d for x in v)
    for i, x, lo, hi in zip(metrics, mean, minus, plus):
        z = exp(-n * i.h - i.eps)
        assert abs(x - i.h * (F(n) + F(2 * p) / d) - i.twice_b - i.eps) < 5 * z
        assert max(abs(lo - 2 * i.h), abs(hi - 2 * i.h)) < 10 * z
    for slope in (minus, plus):
        assert slope[2] * mean[1] < slope[1] * mean[2]
    H = normal(v, tuple(a + b for a, b in zip(minus, plus)))
    assert dot(H, minus) < 0 < dot(H, plus)
    return H


def corpus():
    cases = set()

    def add(w, sheet=1):
        cases.add((sheet, tuple(w)))

    # Both initial sheets of every closed word, without quotienting by
    # rotation, reversal or imprimitive powers.
    for alphabet, maximum in (((-3, -2, -1, 1, 2, 3), 4), ((-1, 1), 8)):
        for size in range(1, maximum + 1):
            for w in product(alphabet, repeat=size):
                if sum(k % 2 == 0 for k in w) % 2 == 0:
                    add(w)
                    add(w, -1)
    for n in (1, 3, 5):
        for size in range(1, 7):
            for w in product((n, n + 2), repeat=size):
                add(w)
                add(w, -1)
                add((-k for k in reversed(w)), -1)
        for num, den in ((1, 2), (2, 5), (34, 89), (89, 233)):
            w = mechanical(n, num, den)
            add(w)
            add(w * 4 + (n,))
            add(w * 4 + (-n,))
            add(w * 4 + (n + 1, n + 1))
    for n in range(1, 12):
        pair = (n, -n)
        add(pair)
        add(pair, -1)
        add(pair * 2)
        add(pair * 97 + (n + 1, -n - 1))
        add(pair * 97 + (n, n))
        add(pair * 97 + (31, -31))
    add((1,) * 257 + (-1,) * 257)
    add((1, -1) * 257 + (1, 1), -1)
    return sorted(cases, key=lambda v: (len(v[1]), v))


def repeats(word, block):
    """Is the oriented list a cyclic permutation of a power of block?"""
    d = len(block)
    return len(word) % d == 0 and any(
        word == (block[j:] + block[:j]) * (len(word) // d) for j in range(d)
    )


def parameters(perturbed):
    L = exp(F(-12))
    base = [
        (F(40), 6 - F("1.96") * L, F("-1e-10")),
        (F(20), F(3), F(0)),
        (F(80), 12 - F("4.9") * L, F(0)),
    ]
    if perturbed:
        changes = [
            ("1e-13", "-1e-13", "-1e-13"),
            ("-2e-13", "3e-13", "3e-17"),
            ("3e-13", "2e-13", "-2e-17"),
        ]
        base = [tuple(x + F(y) for x, y in zip(row, shift)) for row, shift in zip(base, changes)]
    return tuple(Metric(*row) for row in base)


def verify(metrics, cases):
    # At 1792 bits ordinary roundoff is below 10^-530. No small *positive*
    # observation is silently classified as a contact. An unresolved gap fails.
    tol = F("1e-445")
    h = tuple(i.h for i in metrics)
    R = tuple(i.R for i in metrics)
    eps = tuple(i.eps for i in metrics)
    D = tuple(i.twice_b + i.eps for i in metrics)
    L0, q = exp(F(-12)), exp(-h[1])
    B = tuple(i.distance(i.h + i.eps) for i in metrics)
    C = tuple(i.distance(i.h - i.eps) for i in metrics)
    V = {n: tuple(i.half_alternating(n) for i in metrics) for n in range(1, 13)}

    @cache
    def lengths(sheet, word):
        return tuple(length(i.matrix(word, sheet)) for i in metrics)

    # Separate analytic checks of the formulas at B,C and V_n, including
    # the first exponentially small correction to the linear asymptote.
    for sheet, cuff in ((1, B), (-1, C)):
        for k in (1, -1):
            assert max(abs(x - y) for x, y in zip(lengths(k * sheet, (k,)), cuff)) < tol
    for n in V:
        for sheet in (1, -1):
            for i, x, v in zip(metrics, lengths(sheet, (n, -n)), V[n]):
                assert abs(x - 2 * v) < tol
                z = exp(-n * i.h)
                c = 2 * (1 - exp(-2 * i.R)) * cosh(i.eps if n % 2 else 0)
                assert abs((n * i.h + 2 * i.R - x / 2) / z - c) < 5 * z + F("1e-100")

    U = normal(B, C, coordinate=1)
    K = normal(C, V[1], sign=-1)
    alt_limit, fwd_limit = normal(h, R), normal(h, D)
    assert dot(U, h) > F(".0018") and dot(U, V[1]) > F(".0024")
    assert F(".0024") < K[1] < F(".0026") and F(".49") < K[2] < F(".51")
    assert dot(K, B) > 0 and dot(K, h) > F("4e-6")
    assert max(abs(dot(alt_limit, h)), abs(dot(fwd_limit, h))) < tol
    edges = {n: normal(V[n], V[n + 1]) for n in range(1, 12)}
    for n, H in edges.items():
        assert all(F(".35") <= -x <= F(".45") for x in H[1:])
        assert F(".5") < dot(H, h) / q**n < 1

    # Constant contacts at both endpoints of each calibration interval.
    # For rational interior contacts use the midpoint of the two derivatives.
    forwards = []
    for n, max_d in ((1, 5), (3, 3), (5, 2)):
        for k, slope in ((n, "2e-4"), (n + 2, "1e-5")):
            a = F(slope) * q**n
            H = normal((h[0] - a, h[1], h[2]), lengths(1, (k,)))
            forwards.append((n, (k,), H))
        for d in range(2, max_d + 1):
            for p in range(1, d):
                if gcd(p, d) == 1:
                    forwards.append((n, mechanical(n, p, d), rational_normal(metrics, n, p, d)))
    for n, w, H in forwards:
        assert F("1e-5") - tol < dot(H, h) / q**n < F("2e-4") + tol
        assert abs(dot(H, D)) < F(".001") * n * q**n
        assert F("4.7e-5") < -H[1] < F("5.4e-5") and F(".49") < -H[2] < F(".51")
        assert F(".8e-10") < -dot(H, eps) < F("1.2e-10")

    positive, hits = {}, {}
    zero_max = F(0)

    def check(name, value, contact, lower=0):
        nonlocal zero_max
        if contact:
            assert abs(value) < tol and lower == 0, (name, sheet, word, value, lower)
            hits[name] = hits.get(name, 0) + 1
            zero_max = max(zero_max, abs(value))
        else:
            assert value > tol and value >= lower, (name, sheet, word, value, lower)
            positive[name] = min(value, positive.get(name, value))

    active_contacts = set()
    for sheet, word in cases:
        v = lengths(sheet, word)
        legs = itinerary(sheet, word)
        m = tuple(abs(k) for k in word)
        turns = sum(k * word[j - 1] < 0 for j, k in enumerate(word))
        alternating = turns == len(word) and min(m) == max(m)
        unit = max(m) == 1
        on_C = unit and turns == 0 and sheet * word[0] == -1
        check("U", dot(U, v), unit and turns == 0)
        check("K", dot(K, v), on_C or (unit and alternating))

        T2 = F(len(word) - turns) + sum(
            q ** (2 * min(m[j - 1], m[j]))
            for j in range(len(word))
            if word[j - 1] * word[j] < 0 and m[j - 1] != m[j]
        )
        check(
            "alternating limit",
            dot(alt_limit, v),
            False,
            F(".0002") * (T2 + sum(q**k for k in m)),
        )
        check("forward limit", dot(fwd_limit, v), False)
        for n, H in edges.items():
            bad = sum(q**k + q**n for k in m if k not in (n, n + 1))
            check("edges", dot(H, v), alternating and m[0] in (n, n + 1), F(".0002") * (T2 + bad))

        oriented = word if sheet == 1 else tuple(-k for k in reversed(word))
        for n, block, H in forwards:
            contact = repeats(oriented, block)
            if contact:
                active_contacts.add((n, block))
            check("forward", dot(H, v), contact)
            repl = tuple(n if k <= n + 1 else n + 2 for k in m)
            bad = sum(
                q ** min(abs(k), n) for s, k in legs if abs(k) not in (n, n + 2) or s * k < 0
            )
            loss = dot(H, v) - dot(H, lengths(1, repl))
            check("replacement", loss, not (turns or bad), F(".4") * L0 * turns + F("1e-5") * bad)

    assert len(active_contacts) == len(forwards)
    print("  U =", tuple(f"{x:.14g}" for x in U), " K =", tuple(f"{x:.14g}" for x in K))
    print(
        "  U(h), U(V1), K(h), K(B) =",
        " ".join(f"{x:.10g}" for x in (dot(U, h), dot(U, V[1]), dot(K, h), dot(K, B))),
    )
    print(
        f"  {len(edges)} edges, {len(forwards)} forward supports, {sum(hits.values())} expected zeros"
    )
    print(f"  Largest absolute error at expected zero: {zero_max:.4g}")
    print("  Smallest positive values by test (raw, unnormalized)")
    for key, value in positive.items():
        print(f"    {key:<20} {value:.9g}")
    return (
        *U,
        *K,
        *alt_limit,
        *fwd_limit,
        *positive.values(),
        *(x for edge in edges.values() for x in edge),
        *(x for _, _, form in forwards for x in form),
    )


def main():
    cases = corpus()
    print(
        f"{len(cases)} based signed lists per triple, longest {max(len(w) for _, w in cases)} jumps."
    )
    for perturb in (False, True):
        results = []
        for bits in (1792, 2304):
            Metric.step.cache_clear()
            g.get_context().precision = bits
            print("Perturbed" if perturb else "Base", f"triple at {bits} bits", flush=True)
            results.append(verify(parameters(perturb), cases))
        for a, b in zip(*results, strict=True):
            assert abs(a - b) <= F("1e-80") * max(abs(b), F("1e-350")), (a, b)
    print("PASS. Numerical checks only. The infinite families require the proof.")


if __name__ == "__main__":
    main()
