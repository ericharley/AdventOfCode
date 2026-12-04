from itertools import combinations

with open("input.txt") as f:
    points = { r + c*1j for r, row in enumerate(f) for c, ch in enumerate(row) if ch == '#' }

# Part 1
squares = set()
for a, b in combinations(points, 2):
    v = b - a
    if abs(v.real) != abs(v.imag):
        continue

    c, d = a + v.real, a + v.imag*1j

    if c in points and d in points:
        squares.add(frozenset((a, b, c, d)))

print(len(squares))

# Part 2
squares = set()
for a, b in combinations(points, 2):
    v = (b - a) * 1j
    c, d = b + v, a + v
    if c in points and d in points:
        squares.add(frozenset((a, b, c, d)))

print(len(squares))
