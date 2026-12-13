"""Exact checks for The length of a bend. Run with uv run notes/verify_spectrum.py."""

from fractions import Fraction
from itertools import combinations
from math import comb


def determinant(a):
    if not a:
        return 1
    return sum(
        (-1) ** j * x * determinant([row[:j] + row[j + 1 :] for row in a[1:]])
        for j, x in enumerate(a[0])
    )


def sym4_entry(i, j):
    # Coefficient of X^(4-i) Y^i in (X+Y)^(4-j) (X-Y)^j.
    return sum(
        (-1) ** p * comb(j, p) * comb(4 - j, i - p) for p in range(min(j, i) + 1)
    )


def minor(rows, cols):
    return determinant([[sym4_entry(i, j) for j in cols] for i in rows])


def law(k):
    """Entries are winding exponent, bend weight (up to a shift), multiplicity."""
    result = []
    top = tuple(range(k))
    for subset in combinations(range(5), k):
        # The eigenbasis change squares to 16 I in degree four.
        probability = Fraction(minor(subset, top) * minor(top, subset), 16**k)
        multiplicity = probability * 2 ** (k * (5 - k))
        assert multiplicity > 0 and multiplicity.denominator == 1
        m = [4 - 2 * i for i in subset]
        bend = sum(x**4 - 17 * x**2 for x in m)
        result.append((sum(subset) - sum(top), bend, int(multiplicity)))
    return sorted(result)


def check():
    numerator = [0] * 13
    tail = {}
    for k, weight in enumerate((-3, 2, 2, -3), start=1):
        entries = law(k)
        n = k * (5 - k)
        assert entries == sorted((n - a, b, c) for a, b, c in entries)
        for j in range(n + 1):
            assert sum(c for a, b, c in entries if a == j) == comb(n, j)
        assert entries[0][0] == 0 and entries[1][0] == 1 and entries[2][0] > 1
        jump = entries[1][1] - entries[0][1]
        tail[jump] = tail.get(jump, 0) + weight * entries[1][2]
        for (a, x, p), (b, y, q) in combinations(entries, 2):
            for j in range(13 - 2 * n):
                numerator[a + b + j] += (
                    weight * p * q * (x - y) ** 2 * comb(12 - 2 * n, j)
                )

    assert tail == {-36: -12, 36: -12, 52: 12, -52: 12}
    coefficients = [4096, 57344, 17920, 4096, 2192, 352]
    expected = [0] * 13
    for j, c in enumerate(coefficients):
        for i in range(2 * j + 1):
            expected[6 - j + i] += 48 * c * (-1) ** i * comb(2 * j, i)
    # The second derivative is twice the coefficient of t^2.
    assert numerator == [2 * x for x in expected]
    print(
        "Verified all four exterior powers, the winding tail and the positive polynomial."
    )


if __name__ == "__main__":
    check()
