import collections


def take_steps(data):
    sequence_length = len("roygbv")
    steps = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }

    pos = 0
    for step in data:
        current = pos % sequence_length
        target = steps[step]
        diff = target - current
        to_take = diff % sequence_length
        if to_take == 0:
            to_take = sequence_length
        yield to_take
        pos += to_take


def rearrange_data(data):
    sequence = "roygbv"
    counts = collections.Counter(data)
    pos = 0

    new_data = []
    while counts:
        # The biggest step comes from repeating the current "symbol".
        # If that's not available, it's to whichever symbol comes before it.
        # Loop until an available symbol is found.
        target_pos = pos % len(sequence)
        while sequence[target_pos] not in counts:
            target_pos -= 1
            target_pos %= len(sequence)
        symbol = sequence[target_pos]
        new_data.extend([symbol] * counts[symbol])
        del counts[symbol]
    return "".join(new_data)



with open("02.txt") as input_file:
    data = "".join(line.strip() for line in input_file)

taken = sum(take_steps(data))
print(taken)

rearranged = rearrange_data(data)
maximum_taken = sum(take_steps(rearranged))
print(maximum_taken)
