"""Finite checks for polynomial occupation-moment coding; Python stdlib only."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, cos, exp, floor, inf, pi, sin, sqrt
from random import Random


def marks(i, q):
    return tuple(comb(i, j) if i >= j else 0 for j in range(q + 1))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def moments(bits, q):
    s = (0,) * (q + 1)
    for i, b in enumerate(bits, 1):
        if b:
            s = add(s, marks(i, q))
    return s


def extend(counts, i, q):
    ans = counts.copy()
    v = marks(i, q)
    for s, m in counts.items():
        ans[add(s, v)] += m
    return ans


def count_vectors(n, q):
    counts = Counter({(0,) * (q + 1): 1})
    for i in range(1, n + 1):
        counts = extend(counts, i, q)
    return counts


def project(counts, active):
    ans = Counter()
    for s, c in counts.items():
        ans[tuple(s[j] for j in active)] += c
    return ans


def box_count_and_rank(n, q, ranges):
    """Suffix-completion count, with exact lexicographic rank and unrank."""

    def valid(s):
        return all(lo <= a <= hi for a, (lo, hi) in zip(s, ranges))

    @lru_cache(None)
    def completions(i, s):
        if i == n:
            return int(valid(s))
        return completions(i + 1, s) + completions(i + 1, add(s, marks(i + 1, q)))

    initial = (0,) * (q + 1)

    def rank(bits):
        if len(bits) != n or any(b not in (0, 1) for b in bits):
            return None
        s, r = initial, 0
        for i, b in enumerate(bits):
            if b:
                r += completions(i + 1, s)
                s = add(s, marks(i + 1, q))
        return r if valid(s) else None

    def unrank(r):
        if not 0 <= r < completions(0, initial):
            return None
        out, s = [], initial
        for i in range(n):
            zero = completions(i + 1, s)
            b = int(r >= zero)
            out.append(b)
            if b:
                r -= zero
                s = add(s, marks(i + 1, q))
        assert r == 0 and valid(s)
        return tuple(out)

    return completions(0, initial), rank, unrank


def bin_lengths(n, widths, eps):
    q = len(widths)
    return (1,) + tuple(
        max(1, floor(min(n ** (j + 0.5),
                         1 + sqrt(2 * eps) / (q * sigma) if sigma else inf)))
        for j, sigma in enumerate(widths, 1)
    )


def choose_box(counts, lengths):
    buckets = Counter()
    for s, c in counts.items():
        buckets[tuple(t // l for t, l in zip(s, lengths))] += c
    index, count = buckets.most_common(1)[0]
    ranges = tuple((i * l, (i + 1) * l - 1) for i, l in zip(index, lengths))
    inside = Counter({s: c for s, c in counts.items()
                      if all(lo <= t <= hi for t, (lo, hi) in zip(s, ranges))})
    assert sum(inside.values()) == count
    return ranges, inside, count


def kernel(s, t, widths, gaussian):
    if s[0] != t[0]:
        return 0.0
    p = 1.0
    for j, sigma in enumerate(widths, 1):
        r = sigma * (s[j] - t[j])
        if gaussian:
            p *= exp(-r * r / 2)
        elif r:
            p *= (sin(r / 2) / (r / 2)) ** 2
    return p


def bounded_cosine(s, t, coeffs):
    assert s[0] == t[0]
    return cos(sum(w * (s[j] - t[j]) for j, w in enumerate(coeffs, 1)))


def box_and_row_checks():
    n, eps = 9, 0.10
    cases = [(), (0,), (0.2,), (0, 0), (0.2, 0), (0, 0.04),
             (0.01, 0.04), (0.12, 0.08), (0.02, 0.01),
             (0.12, 0, 0.02)]
    cached = {q: count_vectors(n, q) for q in range(4)}
    tested_words = 0
    for widths in cases:
        q = len(widths)
        counts = cached[q]
        lengths = bin_lengths(n, widths, eps)
        ranges, inside, m = choose_box(counts, lengths)
        num, rank, unrank = box_count_and_rank(n, q, ranges)
        assert num == m
        words = list(product((0, 1), repeat=n))
        accepted = [w for w in words if rank(w) is not None]
        assert len(accepted) == num
        for i, word in enumerate(accepted):
            assert rank(word) == i and unrank(i) == word
        assert unrank(-1) is None and unrank(num) is None
        tested_words += len(words)

        for s in inside:
            for t in inside:
                # The pairwise cosine bound (not just average-state fidelity)
                # proves the guarantee for every logical input.
                assert sum(w * abs(s[j] - t[j])
                           for j, w in enumerate(widths, 1)) <= sqrt(2 * eps) + 1e-12
                assert kernel(s, t, widths, True) >= 1 - eps - 1e-12
                for coeffs in product(*[(-w, w) for w in widths]):
                    assert bounded_cosine(s, t, coeffs) >= 1 - eps - 1e-12

        active = (0,) + tuple(j for j, w in enumerate(widths, 1)
                              if w and 1 + 1 / w <= n ** (j + 0.5))
        marginal = project(counts, active)
        for gaussian in (True, False):
            # Finite version of the active-coordinate row-sum inequality:
            # exact maximal marginal count times finite sums of the kernels.
            bound = float(max(marginal.values()))
            for j in active[1:]:
                maxdiff = sum(marks(i, q)[j] for i in range(1, n + 1))
                vals = []
                for d in range(-maxdiff, maxdiff + 1):
                    z = widths[j - 1] * d
                    vals.append(exp(-z * z / 2) if gaussian
                                else (sin(z / 2) / (z / 2)) ** 2 if z else 1)
                bound *= sum(vals)
            for s in counts:
                row = sum(c * kernel(s, t, widths, gaussian)
                          for t, c in counts.items())
                assert row <= bound * (1 + 1e-12), (widths, active, row, bound)
        print(f"Widths {widths}: box dimension {m}, active moments {active}")
    print("Rank, unrank, invalid words, code fidelities and row sums:",
          tested_words, "enumerated word/case combinations")


def det(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1) ** i * a[0][i] *
               det([r[:i] + r[i + 1:] for r in a[1:]]) for i in range(len(a)))


def covariance_and_counts():
    for q in range(4):
        for n in (4, 7, 9):
            brute = Counter(moments(bits, q)
                            for bits in product((0, 1), repeat=n))
            counts = count_vectors(n, q)
            assert counts == brute and sum(counts.values()) == 2 ** n
            means = [sum(Fraction(c * s[j], 2 ** n) for s, c in counts.items())
                     for j in range(q + 1)]
            for j in range(q + 1):
                for k in range(q + 1):
                    empirical = sum(Fraction(c, 2 ** n) *
                                    (s[j] - means[j]) * (s[k] - means[k])
                                    for s, c in counts.items())
                    exact = Fraction(sum(marks(i, q)[j] * marks(i, q)[k]
                                         for i in range(1, n + 1)), 4)
                    assert empirical == exact
    a = (1, 0, 0, 1, 0, 1, 1, 0)
    b = tuple(1 - v for v in a)
    assert moments(a, 2) == moments(b, 2) == (4, 18, 42)
    # Limit covariance for j = 0,1,2, and affine subcase.
    fact = (1, 1, 2)
    cov = [[Fraction(1, 4 * fact[j] * fact[k] * (j + k + 1))
            for k in range(3)] for j in range(3)]
    assert det([r[:2] for r in cov[:2]]) == Fraction(1, 192)
    assert det(cov) == Fraction(1, 552960)
    c = 192 * sqrt(15) / (2 * pi) ** 1.5
    print(f"Exact chirp limiting normalization: {c:.9f}")
    m = Counter({(0, 0, 0): 1})
    checks = {8: 2, 12: 5, 16: 22, 20: 98, 24: 617}
    for n in range(1, 25):
        m = extend(m, n, 2)
        if n in checks:
            largest = max(m.values())
            assert largest == checks[n]
            print(f"n={n}, chirp sector max={largest}, scaled={largest*n**4.5/2**n:.6f}")
    print("Enumeration, covariance, and exact chirp sectors: passed")


def idist(z):
    return abs(z - round(z))


def finite_difference_checks():
    rng = Random(20261221)
    cases = 0
    for m in (1, 2, 3):
        n = 32
        for _ in range(20):
            t = [Fraction(rng.randint(-256, 256), 512) for _ in range(m + 1)]
            p = [sum(t[j] * v for j, v in enumerate(marks(i, m)))
                 for i in range(1, n + 1)]
            e = sum(idist(v) ** 2 for v in p)
            for h in range(1, n // (2 * m) + 1):
                target = t[m] * h ** m
                for i in range(n - m * h):
                    diff = sum((-1) ** (m - k) * comb(m, k) * p[i + k * h]
                               for k in range(m + 1))
                    assert diff == target
                assert (n - m * h) * idist(target) ** 2 <= 4 ** m * e
                cases += 1
    print(f"Exact rational finite-difference and energy inequalities: {cases} cases")


if __name__ == "__main__":
    covariance_and_counts()
    box_and_row_checks()
    finite_difference_checks()
    print("Polynomial drift checks passed (finite tests; see the analytical proof).")
