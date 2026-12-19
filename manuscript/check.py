"""Enumerate paths in the four-arm tree and test periodic depth colorings."""
from collections import Counter
from itertools import combinations

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

vertices = range(17)
neighbors = [set() for _ in vertices]
for start in (1, 5, 9, 13):
    for i in range(start, start + 4):
        parent = 0 if i == start else i - 1
        neighbors[parent].add(i)
        neighbors[i].add(parent)


def paths():
    for start in vertices:
        seen = {start}
        queue = [(start, (start,))]
        for x, path in queue:
            if x >= start:
                yield path
            for y in neighbors[x] - seen:
                seen.add(y)
                queue.append((y, path + (y,)))
        assert len(seen) == 17


geodesics = list(paths())
assert len(geodesics) == 153 and max(map(len, geodesics)) == 9
covered = {tuple(sorted(q)) for p in geodesics for q in combinations(p, 4)}
assert all(q in covered for q in combinations(range(9), 4))
larger = sum(all(q in covered for q in combinations(s, 4))
             for s in combinations(vertices, 10))
assert larger == 0

# A fourth vertex cannot take the common color of a covered preceding triple.
preceding = [[] for _ in vertices]
for a, b, c, d in sorted(covered):
    preceding[d].append((a, b, c))


def extend(colors):
    i = len(colors)
    if i == 17:
        return True
    forbidden = {colors[a] for a, b, c in preceding[i]
                 if colors[a] == colors[b] == colors[c]}
    return any(extend(colors + [x]) for x in range(3) if x not in forbidden)


# Color names may be permuted to put color 0 at the hub.
assert not extend([0])
depth_mod_four = [0] + [1, 2, 3, 0] * 4
assert all(len({depth_mod_four[i] for i in q}) >= 2 for q in covered)
print(len(geodesics), "paths,", len(covered), "covered four-sets")
print("Clique number 9, chromatic number 4 at k=4, d=8.")

# For a fixed palette, test the longest admissible path at each split.
# Shorter paths are prefixes. Shifting the root depth permutes color names.
pairs = splits = 0
for k in range(3, 31):
    for d in range(k - 1, 101):
        q = max(1 + d // (k - 1), 1 + (d - 2) // (k - 2))
        pairs += 1
        for left in range(d + 1):
            path = [abs(i - left) % q for i in range(d + 1)]
            assert max(Counter(path).values()) < k
            splits += 1
print(pairs, "parameter pairs,", splits, "path splits through length 100.")
