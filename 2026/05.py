"""
For Part 1 we just run every sequence of length 3 - there's only 729 for a 
9 button microwave.

Part 2 is just a walk over all possible outcomes - a simple DFS suffices
because we're limited to 10,000 output values.
"""


def sequences(operations, limit=3):
    if not limit:
        return
    for op in operations:
        yield [op]
        for subseq in sequences(operations, limit-1):
            yield [op] + subseq


def _replace(value, old, new):
    v = 0
    m = 1
    while True:
        n = value % 10
        value //= 10
        if n == old:
            n = new
        v += m * n
        m *= 10
        if not value:
            break
    return v


def apply(op, value):
    if op == "[bksp]":
        return value // 10
    if op == "[oct]":
        return int(oct(value)[2::])
    if "->" in op:
        l, r = op[1], op[4]
        return _replace(value, int(l), int(r))
    if op[1] == "*":
        m = int(op[2])
        return value * m
    if op[1] == "/":
        d = int(op[2])
        return value // d
    else:
        a = int(op[1])
        return value * 10 + a


def apply_sequence(seq, value=0):
    for op in seq:
        value = apply(op, value)
    return value


def explore(operands, value=0):
    # Basic DFS - manual stack because simple recursion blows our stack
    seen = set()
    stack = [value]
    while stack:
        value = stack.pop()
        for op in operands:
            next_v = apply(op, value)
            if next_v > 9999 or next_v in seen:
                continue
            seen.add(next_v)
            stack.append(next_v)
    return seen


with open("05.txt") as input_f:
    operations = input_f.readline().strip().split(" ")

all_sequences = sequences(operations)
results = set()

for sequence in all_sequences:
    v = apply_sequence(sequence)
    results.add(v)

print(sum(results))

outcomes = explore(operations)
print(sum(outcomes))
