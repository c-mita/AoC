"""
There might be a way to push the arithmetic further, but this was enough.

Consider the barcode ??bg?v??
There exists a sequence of instructions that produce this output when repeated.
This sequence has length "n"

Then:
2 % n -> b
3 % n -> g
5 % n -> v

So we just test potential values of n and check if these constraints are
satisifed. The first n that does not lead to an inconsistency is the smallest
possible one.

Even though our implementation is O(n^2),
this is sufficient for Part 2 as well (~100 ms) since failures are usually
detected quickly.
"""


def solve_seq_len(line):
    if not line:
        raise ValueError("Invalid line")

    def test_for_n(n, line):
        values = {}
        for k, c in enumerate(line):
            if c == "?":
                continue
            slot = k % n
            if slot in values and c != values[slot]:
                return False
            values[slot] = c
        return True

    n = 1
    while True:
        if test_for_n(n, line):
            return n
        n += 1


with open("04.txt") as input_f:
    data = [l.strip() for l in input_f.readlines()]

total = sum(solve_seq_len(line) for line in data)
print(total)

combined = "".join(data)
solution = solve_seq_len(combined)
print(solution)
