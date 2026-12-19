def find_index(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return None

# tests
planets = ["Mercury", "Venus", "Earth", "Mars"]

assert find_index(planets, "Earth") == 2
assert find_index(planets, "Mercury") == 0
assert find_index(planets, "Pluto") is None
assert find_index([], "Mars") is None
print("all tests pass")