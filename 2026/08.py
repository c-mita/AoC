"""
Actually surprisingly straightforward.

Part 2 is Part 1 but with a huge offset.

Note that each "step" in the problem description only ever appends to the
sequence. And it does so by appending predictable values from earlier in the
sequence. So consider the completed "infinite" sequence.

Then our problem is just determining the value of a small number of elements
in this sequence.

Consider an index "n". It was added by some step "t".
"t" is the first step that solves:
    n <= l + t * (t+1) / 2
Where l is the initial length
(this is because each step t adds t values to the sequence)

After solving the quadratic, we can then identify what index into the slice
that was added at step t our original query index corresponds to. Call it "st".

Since our slice is an exact copy of the reverse of the slice starting at "t" 
with length "t", the "predecessor" of our sequence index is at index:
    2t - st

This gives us a new index to query. Repeat until we're inside the starting key
and just read off the value.

This requires very few jumps relative to the required sequence length
(I think O(n^1/4) where n is the initial query index).
"""


import math


def find_predecessor(idx, key_length):
    # idx "n" was added at step "t" where t is the smallest integer s.t.:
    # n <= l + (t * (t+1)) / 2
    # (l key length)
    # so t = (sqrt(8n + 1 - 8l) - 1) / 2
    # take the slice_idx (index of idx in the slice that was added at t)
    # then that was taken from the "reverse" of that index in a slice
    # starting at t
    if idx < key_length:
        raise ValueError("No predecessor")
    step = 0.5 * (math.sqrt(8*idx - 8*key_length + 1) - 1)
    step = int(step)
    slice_start = key_length + (step * (step + 1)) // 2
    slice_idx = idx - slice_start

    origin_idx = step * 2 - slice_idx
    return origin_idx


def find_origin(idx, key_length):
    while idx >= key_length:
        idx = find_predecessor(idx, key_length)
    return idx


def find_password(key, offset, length):
    values = []
    for l in range(length):
        origin = find_origin(offset + l, len(key))
        values.append(key[origin])
    return "".join(values)


INPUT_KEY = "scqtfwkp"
INPUT_START = 1324
INPUT_LENGTH = 16
PART_2_OFFSET = 100000000000000

p1 = find_password(INPUT_KEY, INPUT_START-1, INPUT_LENGTH)
print(p1)
p2 = find_password(INPUT_KEY, INPUT_START + PART_2_OFFSET - 1, INPUT_LENGTH)
print(p2)
