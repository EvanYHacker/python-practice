def bar(label, count):
    return label + ": " + "#" * count


# tests
assert bar("Mon", 3) == "Mon: ###"
assert bar("Sun", 1) == "Sun: #"
assert bar("Tue", 0) == "Tue: "
print("all tests pass")

