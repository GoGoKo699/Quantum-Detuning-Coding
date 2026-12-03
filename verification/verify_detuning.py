#!/usr/bin/env python3
"""Finite checks for affine phase noise on synchronized qubit slots."""

import cmath
import itertools
import math
from collections import Counter
from statistics import NormalDist


def charge_counts(n):
    """counts[w][s] is the number of w-subsets of {1, ..., n} summing to s."""
    counts = [Counter() for _ in range(n + 1)]
    counts[0][0] = 1
    for index in range(1, n + 1):
        for weight in range(index, 0, -1):
            for index_sum, multiplicity in counts[weight - 1].items():
                counts[weight][index_sum + index] += multiplicity
    return counts


def charges(bits):
    return sum(bits), sum(index * bit for index, bit in enumerate(bits, 1))


def check_charge_counts():
    for n in (4, 6, 10):
        counts = charge_counts(n)
        direct = Counter(charges(bits) for bits in itertools.product((0, 1), repeat=n))
        from_dp = {
            (weight, index_sum): count
            for weight, row in enumerate(counts)
            for index_sum, count in row.items()
        }
        assert dict(direct) == from_dp
        for weight, row in enumerate(counts):
            total = math.comb(n, weight)
            mean = weight * (n + 1) / 2
            centered_second_moment = sum(count * (index_sum - mean) ** 2
                                         for index_sum, count in row.items())
            variance = weight * (n - weight) * (n + 1) / 12
            assert sum(row.values()) == total
            assert math.isclose(centered_second_moment, total * variance, abs_tol=1e-12)
        largest_shell = max(direct.values())
        print(f"n={n:2d}: direct enumeration agrees, largest exact shell={largest_shell}")

    counts = charge_counts(4)
    assert charges((1, 0, 0, 1)) == charges((0, 1, 1, 0)) == (2, 5)
    assert counts[2][5] == max(max(row.values()) for row in counts) == 2


def gaussian_gram(x, y, sigma):
    weight_x, sum_x = charges(x)
    weight_y, sum_y = charges(y)
    if weight_x != weight_y:
        return 0.0
    return math.exp(-0.5 * (sigma * (sum_x - sum_y)) ** 2)


def sinesquared_characteristic(sigma, difference):
    argument = sigma * difference / 2
    return (math.sin(argument) / argument) ** 2 if argument else 1.0


def check_characteristic_functions():
    pairs = (
        ((1, 0, 0, 1), (0, 1, 1, 0)),
        ((1, 1, 0, 0), (0, 0, 1, 1)),
        ((1, 0, 0, 0), (1, 1, 0, 0)),
    )
    sigma = 0.3
    steps = 1800
    normal_samples = tuple(-9.0 + 18.0 * (i + 0.5) / steps for i in range(steps))
    normal_density = tuple(math.exp(-0.5 * z * z) for z in normal_samples)
    normal_mass = sum(normal_density)
    uniform_samples = tuple((i + 0.5) / steps - 0.5 for i in range(steps))

    for x, y in pairs:
        weight_x, sum_x = charges(x)
        weight_y, sum_y = charges(y)
        difference = sum_x - sum_y
        angle_average = sum(
            cmath.exp(2j * math.pi * j * (weight_x - weight_y) / 5)
            for j in range(5)
        ) / 5
        normal_average = sum(
            mass * cmath.exp(1j * sigma * z * difference)
            for z, mass in zip(normal_samples, normal_density)
        ) / normal_mass
        assert abs(angle_average * normal_average - gaussian_gram(x, y, sigma)) < 1e-10

        uniform_average = sum(
            cmath.exp(1j * sigma * z * difference) for z in uniform_samples
        ) / steps
        triangle = sinesquared_characteristic(sigma, difference)
        assert abs(angle_average * uniform_average**2
                   - (triangle if weight_x == weight_y else 0)) < 1e-7
    print("Gaussian and triangular Gram entries agree with direct angle quadrature")


def gaussian_kernel(sigma, difference):
    return math.exp(-0.5 * (sigma * difference) ** 2)


def fidelity_from_counts(row, sigma):
    total = sum(row.values())
    histogram = tuple((index_sum, count / total) for index_sum, count in row.items())
    return sum(
        probability * other_probability * gaussian_kernel(sigma, index_sum - other_sum)
        for index_sum, probability in histogram
        for other_sum, other_probability in histogram
    )


def max_row_sum(counts, sigma, characteristic):
    largest_sum = max(max(row) - min(row) for row in counts)
    kernel = tuple(characteristic(sigma, distance) for distance in range(largest_sum + 1))
    return max(
        sum(count * kernel[abs(index_sum - other_sum)] for other_sum, count in row.items())
        for row in counts for index_sum in row
    )


def check_fixed_error_examples():
    n, epsilon = 32, 0.05
    counts = charge_counts(n)
    weight = n // 2
    center = weight * (n + 1) // 2
    print(f"Finite block, n={n}, target fidelity={1 - epsilon:.2f}")
    for sigma in (1.0, 1 / n, n**-1.5):
        width = max(1, 1 + min(math.floor(math.sqrt(2 * epsilon) / sigma),
                              math.floor(n**1.5)))
        lower = center - (width - 1) // 2
        band = {index_sum: count for index_sum, count in counts[weight].items()
                if lower <= index_sum < lower + width}
        diameter = max(band) - min(band)
        uniform_fidelity_lower = 1 - 0.5 * (sigma * diameter)**2
        gaussian_fidelity = fidelity_from_counts(band, sigma)
        dimension = sum(band.values())
        gaussian_upper = max_row_sum(counts, sigma, gaussian_kernel) / (1 - epsilon)
        minimax_upper = max_row_sum(counts, sigma, sinesquared_characteristic) / (1 - epsilon)
        assert 1 - epsilon - 1e-12 <= uniform_fidelity_lower <= gaussian_fidelity + 1e-12
        assert dimension <= min(gaussian_upper, minimax_upper) + 1e-6
        print(f"  sigma={sigma:.6f}: M={dimension:,}, F_G={gaussian_fidelity:.6f}, "
              f"F_min≥{uniform_fidelity_lower:.6f}, "
              f"row bounds ≈ {gaussian_upper:,.0f} (Gaussian), "
              f"{minimax_upper:,.0f} (minimax)")


def symmetric_multiply(probabilities, kernel, vector):
    """Apply the kernel matrix weighted by square roots of shell probabilities."""
    square_roots = [math.sqrt(probability) for probability in probabilities]
    weighted = [root * value for root, value in zip(square_roots, vector)]
    size = len(weighted)
    return [
        square_roots[i] * (
            sum(weighted[j] * kernel[i - j] for j in range(i))
            + sum(weighted[j] * kernel[j - i] for j in range(i, size))
        )
        for i in range(size)
    ]


def critical_checks():
    critical_scale = 3.0
    fidelity_limit = (1 + critical_scale**2 / 24)**-0.5
    spectral_limit = 2 / (1 + math.sqrt(1 + critical_scale**2 / 12))
    print(f"Critical scale a={critical_scale:g}: limit references "
          f"F_G={fidelity_limit:.6f}, spectral={spectral_limit:.6f}")

    for n in (16, 32, 64):
        row = charge_counts(n)[n // 2]
        assert len(row) == max(row) - min(row) + 1
        total = sum(row.values())
        probabilities = [row[index_sum] / total
                         for index_sum in range(min(row), max(row) + 1)]
        square_roots = [math.sqrt(probability) for probability in probabilities]
        kernel = [gaussian_kernel(critical_scale * n**-1.5, distance)
                  for distance in range(len(row))]
        vector = square_roots
        fidelity = None
        for _ in range(8):
            updated = symmetric_multiply(probabilities, kernel, vector)
            rayleigh = math.fsum(value * result for value, result in zip(vector, updated))
            if fidelity is None:
                fidelity = rayleigh
            norm = math.sqrt(math.fsum(value * value for value in updated))
            vector = [value / norm for value in updated]
        updated = symmetric_multiply(probabilities, kernel, vector)
        rayleigh = math.fsum(value * result for value, result in zip(vector, updated))
        ratio = [result / value for value, result in zip(vector, updated)]
        lower, upper = min(ratio), max(ratio)
        assert lower - 1e-13 <= rayleigh <= upper + 1e-13
        assert fidelity <= rayleigh + 1e-13
        assert upper - lower < 1e-5
        print(f"  n={n:2d}: F_G={fidelity:.6f}, spectral≈{rayleigh:.6f}")
    assert abs(fidelity - fidelity_limit) < 0.003
    assert abs(rayleigh - spectral_limit) < 0.003


def check_flagged_encoder():
    n, scale = 10, 3.0
    mid = math.comb(n, n // 2)
    logical_dim = mid + 17
    chosen_weights = (3, 4, 5, 6, 7)
    branches = len(chosen_weights)
    counts = charge_counts(n)
    ranks = min(sum(counts[weight].values()) for weight in chosen_weights)
    variance = 1 / 48
    gaussian = NormalDist(sigma=math.sqrt(variance))
    curvature = (math.sqrt(1 + 4 * variance * scale**2) - 1) / (2 * variance)
    profile = [math.exp(-curvature * gaussian.inv_cdf((j + 0.5) / ranks)**2 / 2)
               for j in range(ranks)]
    norm = math.sqrt(math.fsum(value**2 for value in profile))
    profile = [value / norm for value in profile]
    masses = [0.0] * logical_dim
    basis_maps = []
    for branch, weight in enumerate(chosen_weights):
        words = sorted(counts[weight].elements())
        center = (len(words) - ranks) // 2
        sums = words[center:center + ranks]
        columns = [(j + branch * logical_dim // branches) % logical_dim
                   for j in range(ranks)]
        basis_maps.append((columns, sums))
        assert len(set(columns)) == ranks
        for x, amplitude in zip(columns, profile):
            masses[x] += amplitude**2 * logical_dim / branches
    assert min(masses) > 0
    normalized_masses = [0.0] * logical_dim
    fidelity = 0.0
    for columns, sums in basis_maps:
        amplitudes = [amplitude * math.sqrt(logical_dim / branches / masses[x])
                      for x, amplitude in zip(columns, profile)]
        for x, amplitude in zip(columns, amplitudes):
            normalized_masses[x] += amplitude**2
        fidelity += math.fsum(amp * other_amp * gaussian_kernel(scale * n**-1.5, s - t)
                             for amp, s in zip(amplitudes, sums)
                             for other_amp, t in zip(amplitudes, sums))
    assert max(abs(mass - 1) for mass in normalized_masses) < 1e-12
    fidelity /= logical_dim**2
    converse = max_row_sum(counts, scale * n**-1.5, gaussian_kernel) / logical_dim
    assert 0 < fidelity <= min(1, converse) + 1e-12
    print(f"Flagged encoder n={n}: all {logical_dim} column masses equal one, "
          f"fidelity={fidelity:.6f}")


def main():
    check_charge_counts()
    check_characteristic_functions()
    check_fixed_error_examples()
    critical_checks()
    check_flagged_encoder()


if __name__ == "__main__":
    main()
