import collections


def product(values):
    m = 1
    for v in values:
        print(v)
        m *= v
    return m


with open("01.txt") as input_file:
    ids = list(map(int, [l.strip() for l in input_file]))

frequencies = collections.Counter()
frequencies.update(ids)
ordered = frequencies.most_common()

# could use frequencies.most_common(3) but we need all of them for part 2 anyway
result = product((v for (v, c) in (ordered[0], ordered[1], ordered[2])))
print(result)

result_2 = product((v for (v, c) in (ordered[-1], ordered[-2], ordered[-3])))
print(result_2)
