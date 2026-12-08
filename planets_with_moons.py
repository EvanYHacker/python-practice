def planets_with_moons(planets, min_moons):
    return[ planet for planet, moons in planets 
            if moons >= min_moons ]
       
# tests
planets = [
    ("Mercury", 0),
    ("Earth", 1),
    ("Mars", 2),
    ("Jupiter", 95),
    ("Saturn", 146),
]

assert planets_with_moons(planets, 2) == [
    "Mars", "Jupiter", "Saturn"
]
assert planets_with_moons(planets, 100) == [
    "Saturn"
]
assert planets_with_moons(planets, 500) == []
assert planets_with_moons([], 1) == []
print("all tests pass")