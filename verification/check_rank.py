"""Exact finite verifier for lexicographic weighted-band coding."""

from itertools import product


class BandCode:
    """Rank fixed-weight words whose occupied position sum lies in a band."""

    def __init__(self, n, weight, low, high):
        self.max_sum = n * (n + 1) // 2
        if n < 1 or not 0 <= weight <= n or not 0 <= low <= high <= self.max_sum:
            raise ValueError("Invalid band parameters")
        self.n = n
        self.weight = weight
        self.low = low
        self.high = high
        self.suffix = self._build_table()

    def _build_table(self):
        suffix = [None] * (self.n + 2)
        end = [[0] * (self.max_sum + 1) for _ in range(self.weight + 1)]
        for position_sum in range(self.low, self.high + 1):
            end[0][position_sum] = 1
        suffix[self.n + 1] = end
        for position in range(self.n, 0, -1):
            next_layer = suffix[position + 1]
            layer = [row.copy() for row in next_layer]
            for remaining in range(1, self.weight + 1):
                for position_sum in range(self.max_sum + 1 - position):
                    layer[remaining][position_sum] += next_layer[remaining - 1][
                        position_sum + position
                    ]
            suffix[position] = layer
        return suffix

    @property
    def size(self):
        return self.suffix[1][self.weight][0]

    @property
    def code_dimension(self):
        if self.size == 0:
            return 0
        return 1 << (self.size.bit_length() - 1)

    def _zero_count(self, position, remaining, position_sum):
        return self.suffix[position + 1][remaining][position_sum]

    def unrank(self, index):
        """Return the word at this rank in the full band."""
        if not 0 <= index < self.size:
            raise ValueError("Rank outside the band")
        remaining = self.weight
        position_sum = 0
        bits = []
        for position in range(1, self.n + 1):
            zero_count = self._zero_count(position, remaining, position_sum)
            if index < zero_count:
                bits.append(0)
                continue
            bits.append(1)
            index -= zero_count
            remaining -= 1
            position_sum += position
        return tuple(bits)

    def rank(self, word):
        """Return the full-band rank, or None if the word is outside the band."""
        if len(word) != self.n or any(bit not in (0, 1) for bit in word):
            return None
        if sum(word) != self.weight:
            return None
        if not self.low <= sum(i * bit for i, bit in enumerate(word, 1)) <= self.high:
            return None
        remaining = self.weight
        position_sum = 0
        index = 0
        for position, bit in enumerate(word, 1):
            if bit:
                index += self._zero_count(position, remaining, position_sum)
                remaining -= 1
                position_sum += position
        return index

    def decode_label(self, word):
        """Classical version of code membership and decoded logical label."""
        rank = self.rank(word)
        if rank is None or rank >= self.code_dimension:
            return False, 0
        return True, rank


def check():
    checked_bands = 0
    checked_words = 0
    for n in range(1, 9):
        all_words = list(product((0, 1), repeat=n))
        max_sum = n * (n + 1) // 2
        for weight in range(n + 1):
            center = weight * (n + 1) // 2
            bands = {
                (0, max_sum),
                (center, center),
                (max(0, center - 1), min(max_sum, center + 1)),
                (0, 0),
            }
            for low, high in sorted(bands):
                code = BandCode(n, weight, low, high)
                expected = [
                    word
                    for word in all_words
                    if sum(word) == weight
                    and low <= sum(i * bit for i, bit in enumerate(word, 1)) <= high
                ]
                expected_rank = {word: index for index, word in enumerate(expected)}
                assert code.size == len(expected)
                assert [code.unrank(index) for index in range(code.size)] == expected
                for word in all_words:
                    index = expected_rank.get(word)
                    assert code.rank(word) == index
                    if index is None or index >= code.code_dimension:
                        assert code.decode_label(word) == (False, 0)
                    else:
                        assert code.decode_label(word) == (True, index)
                checked_bands += 1
                checked_words += len(all_words)
    example = BandCode(4, 2, 5, 5)
    assert example.unrank(0) == (0, 1, 1, 0)
    assert example.unrank(1) == (1, 0, 0, 1)
    print(f"Checked {checked_bands} bands and {checked_words} word classifications.")


if __name__ == "__main__":
    check()
