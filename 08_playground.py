from itertools import product
from math import dist, prod
from collections import defaultdict
from itertools import product as iter_product
from math import dist as math_dist

with open("08_data.txt") as file:
    data = file.read()
    data = data.split("\n")
    data = filter(bool, data)
    data = [d.split(",") for d in data]
    data = [map(int, d) for d in data]
    data = [*map(tuple, data)]


def part1(data: list[list[int]]):
    k = 1000
    j = 3

    data = [*product(data, data)]
    data = [*filter(lambda p: p[0] != p[1], data)]

    seen = set()
    filtered_data = []
    for a, b in data:
        if (b, a) not in seen:
            seen.add((a, b))
            filtered_data.append((a, b))
    data = filtered_data

    data.sort(key=lambda p: dist(*p))

    graph = {}
    print(data[:k])

    for coords in data[:k]:
        start, end = coords
        if start not in graph:
            graph[start] = []
        if end not in graph:
            graph[end] = []

        if end not in graph[start]:
            graph[start].append(end)
        if start not in graph[end]:
            graph[end].append(start)

    visited = set()
    components = []

    for node in graph:
        if node not in visited:
            component = []
            queue = [node]
            while queue:
                current = queue.pop(0)
                if current not in visited:
                    visited.add(current)
                    component.append(current)
                    for neighbor in graph.get(current, []):
                        if neighbor not in visited:
                            queue.append(neighbor)
            components.append(component)

    components.sort(key=len, reverse=True)
    largest_components = components[:j]

    print(prod(map(len, largest_components)))


def part2(data: list[list[int]]):
    data = [*iter_product(data, data)]
    data = [*filter(lambda p: p[0] != p[1], data)]

    seen = set()
    filtered_data = []
    for a, b in data:
        if (b, a) not in seen:
            seen.add((a, b))
            filtered_data.append((a, b))
    data = filtered_data

    data.sort(key=lambda p: math_dist(*p))

    parent = {node: node for node in data}

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x, y):
        px, py = find(x), find(y)
        if px != py:
            parent[px] = py
            return True
        return False

    last_pair = None
    for a, b in data:
        if union(a, b):
            last_pair = (a, b)
            roots = set(find(node) for node in data)
            if len(roots) == 1:
                break

    start, end = last_pair
    print(start[0] * end[0])


if __name__ == "__main__":
    part2(data)
