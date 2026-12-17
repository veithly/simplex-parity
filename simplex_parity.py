"""Bit-sliced mod-two operators on all subsets of a small labelled set."""
from functools import lru_cache


def _check_n(n):
    if type(n) is not int or not 0 <= n <= 24:
        raise ValueError("n must be an integer in 0..24")


def _check_word(n, word):
    _check_n(n)
    if type(word) is not int or word < 0 or word.bit_length() > (1 << n):
        raise ValueError("word must be a nonnegative 2**n-bit integer")


@lru_cache(maxsize=32)
def _lows(n, vertex):
    """Masks with vertex absent; as a repeated block, by geometric division."""
    width = 1 << vertex
    return ((1 << (1 << n)) - 1) // ((1 << width) + 1)


def delta(n, word):
    """XOR the input on all one-element deletions at each subset."""
    _check_word(n, word)
    out = 0
    for v in range(n):
        out ^= (word & _lows(n, v)) << (1 << v)
    return out


def contract(n, word, vertex):
    """Read the value at the enlarged subset, or zero if vertex already present."""
    _check_word(n, word)
    if type(vertex) is not int or not 0 <= vertex < n:
        raise ValueError("vertex must be an integer in 0..n-1")
    return (word >> (1 << vertex)) & _lows(n, vertex)


def primitive(n, word, vertex=0):
    """Return an exact preimage for a closed word, raising on nonexistence."""
    _check_word(n, word)
    if n == 0:
        if word:
            raise ValueError("at n=0 only zero has a preimage")
        return 0
    candidate = contract(n, word, vertex)
    if delta(n, candidate) != word:
        raise ValueError("word has no preimage")
    return candidate
