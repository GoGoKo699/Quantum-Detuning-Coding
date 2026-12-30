"""A two-phase code and a direct Bell-versus-worst-input check."""

from fractions import Fraction


def auxiliary(pair, phase_bit):
    # Decoder permutes the two words onto one logical label and two
    # auxiliary basis vectors. Common amplitude factor is 1/sqrt(2).
    return tuple((-1)**(phase_bit * x.bit_count()) for x in pair)


def fidelity(groups, phase_bit, active):
    # An equal superposition of active labels gives the same overlap
    # with or without an orthogonal reference copy of each label.
    vectors = [auxiliary(groups[j], phase_bit) for j in active]
    return Fraction(sum(sum(column)**2 for column in zip(*vectors)),
                    2 * len(active)**2)


n = 10
words = range(2**n)
even = [x for x in words if x.bit_count() % 2 == 0]
odd = [x for x in words if x.bit_count() % 2 == 1]
groups = list(zip(even, odd))
labels = range(len(groups))
for phase_bit in (0, 1):
    assert len({auxiliary(pair, phase_bit) for pair in groups}) == 1
    assert fidelity(groups, phase_bit, labels) == 1

groups[:2] = [(even[0], even[1]), (odd[0], odd[1])]
assert sorted(x for pair in groups for x in pair) == list(words)
bell = fidelity(groups, 1, labels)
worst = fidelity(groups, 1, [0, 1])
assert bell > Fraction(99, 100) and worst == 0
print(f"Faulty grouping, Bell {float(bell):.6f}, two-label superposition {worst}. OK")
