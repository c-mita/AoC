"""
Conceptually straight-forward, if a little fiddly.

Our grid is just given to us as a set of links. To determine the centre, we
identify two corners and walk the diagonals from those (we can do this by
looking at the neighbours of a node on the diagonal and checking where
their neighbours overlap - they only overlap on another diagonal node).
Two parallel walks of diagonals from different corners will intercept right
on the middle node.

For part 2, we re-use our diagonal walker to fill a coordinate map in (making
sure to ignore select nodes during the walk). However our grid orientation at
this point is arbitrary.
So we do some quick transformation testing to identify an orientation that matches
the expected one given by the challenge.
"""


def parse_links(links):
    graph = {}
    for link in links:
        node_str, others = link.split("-")
        node = int(node_str)
        children = list(map(int, others.split(",")))
        if node not in graph:
            graph[node] = set()
        graph[node].update(children)
        for child in children:
            if child not in graph:
                graph[child] = set()
            graph[child].add(node)
    return graph


def corners(graph):
    for node, children in graph.items():
        if len(children) == 2:
            yield node


def walk_diagonal(graph, start, ignore=set()):
    if not len(graph[start] - ignore) <= 2:
        raise ValueError("Start was not a corner")
    visited = set()
    visited.add(start)
    current = start
    while True:
        yield current
        children = []
        for child in graph[current]:
            if child in visited or child in ignore:
                continue
            children.append(child)
            visited.add(child)
        if not children or len(children) == 1:
            # exactly one child occurs when we're running a diagonal that isn't
            # the leading diagonal and we're "ignoring" the diagonal above or below us.
            return
        elif len(children) == 2:
            left, right = children
            overlap = (graph[left] & graph[right]) - visited
            if not len(overlap) == 1:
                raise ValueError("Overlap was not exactly 1")
            current = overlap.pop()
        else:
            raise ValueError("Unexpected number of children")
        visited.add(current)


def fill_coords(graph):
    coords = {}
    heads = set()
    def run_diagonal(start, delta):
        px, py = delta
        for coord in walk_diagonal(graph, start, ignore=heads):
            coords[coord] = (px, py)
            px += 1
            py += 1
 
    start = next(corners(graph))
    run_diagonal(start, (0, 0))
    heads.add(start)
    children = graph[start] - coords.keys()
    if not len(children) == 2:
        raise ValueError("Bad corner")
    row = children.pop()
    col = children.pop()

    px, py = 1, 0
    while True:
        run_diagonal(row, (px, py))
        heads.add(row)
        children = graph[row] - coords.keys()
        if not children:
            break
        if not len(children) == 1:
            raise ValueError("Oops")
        row = children.pop()
        px += 1
    px, py = 0, 1
    while True:
        run_diagonal(col, (px, py))
        heads.add(col)
        children = graph[col] - coords.keys()
        if not children:
            break
        if not len(children) == 1:
            raise ValueError("Oops")
        col = children.pop()
        py += 1

    return coords


def candidate_transforms():
    # After translation, there are only 8 possible linear transformations that can
    # align our grid with the expected result.
    # 4 Rotations (0, 90, 180, 270)
    # 4 mirrors - a vertical, a horizontal, and two diagonals

    def candidate_rotations():
        yield lambda xy: (xy[0], xy[1])
        yield lambda xy: (-xy[1], xy[0])
        yield lambda xy: (-xy[0], -xy[1])
        yield lambda xy: (xy[1], -xy[0])


    def candidate_reflections():
        yield lambda xy: (xy[0], -xy[1])
        yield lambda xy: (-xy[0], xy[1])
        yield lambda xy: (xy[1], xy[0])
        yield lambda xy: (-xy[1], -xy[0])

    yield from candidate_rotations()
    yield from candidate_reflections()


def align_points(coords, targets):
    # Just try out every axis oriented transformation - there aren't many.
    def add_2d(v1, v2):
        r = v1[0] + v2[0], v1[1] + v2[1]
        return r


    def sub_2d(v1, v2):
        r = v1[0] - v2[0], v1[1] - v2[1]
        return r

    translated = [sub_2d(p, coords[0]) for p in coords]
    translated_targets = [sub_2d(p, targets[0]) for p in targets]

    for transform in candidate_transforms():
        for source, target in zip(translated, translated_targets):
            transformed = transform(source)
            if transformed != target:
                break
        else:
            break
    else:
        raise ValueError("No candidate transform identified")

    final_transform = lambda xy: add_2d(transform(sub_2d(xy, coords[0])), targets[0])
    return final_transform


with open("06.txt") as input_f:
    graph = parse_links(l.strip() for l in input_f.readlines())

if len(graph) % 2 == 0:
    raise ValueError("Graph has even number of nodes")


corner_gen = corners(graph)
w1 = walk_diagonal(graph, next(corner_gen))
w2 = walk_diagonal(graph, next(corner_gen))

v1, v2 = next(w1), next(w2)
while v1 != v2:
    v1 = next(w1)
    v2 = next(w2)
print(v1)


coords = fill_coords(graph)

p1_actual = coords[1]
p2_actual = coords[2]
p3_actual = coords[3]

p1_target = 47, 30
p2_target = 29, 59
p3_target = 56, 35

transform = align_points((p1_actual, p2_actual, p3_actual), (p1_target, p2_target, p3_target))
output = transform(coords[2026])
print(f"{output[0]},{output[1]}")
