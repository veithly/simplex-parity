# Simplex Parity

Pure Python operators for a Boolean table indexed by subsets of a small
labelled set. Bit s in the input integer is the value at subset s; s itself
is a vertex mask. The least-significant bit covers the empty set.

    >>> from simplex_parity import delta, contract, primitive
    >>> delta(3, 1)  # the singleton bits have indices 1, 2 and 4
    22
    >>> delta(3, 22)
    0
    >>> contract(3, 22, 1)
    1
    >>> delta(3, primitive(3, 22)) == 22
    True

At each subset, delta takes the XOR over one-element deletions. Applying
it twice gives zero: every pair of removed vertices appears in both orders.
For any vertex v, contract reads the input on the subset enlarged by v,
or zero when v is already present. Thus applying delta and contract in the
two possible orders and XORing their outputs gives the original table.
This yields a preimage for every closed table when n is positive. At n=0
only the zero table has a preimage.

Each input has 2**n bits; n is restricted to 0 through 24. For each vertex
the implementation masks alternating blocks of that bit string and shifts
the result. It caches up to 32 masks; the uncached geometric division can
be expensive on large words. This representation is for dense tables and
is not intended for sparse high-dimensional complexes.

Run with Python 3.9 or later, without dependencies. Use
`python -m unittest -q` and `python -m doctest README.md`.
