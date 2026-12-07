def total_spent(items):
    total = 0
    for item in items:
        total += item["amount"]
    return total


transactions = [
    {"category": "hat", "amount": 18},
    {"category": "scarf", "amount": 7}
]

#normal
assert total_spent(transactions) == 25

#edge
assert total_spent([]) == 0

#tricky
assert total_spent([{"category": "coat", "amount": 15.5}]) == 15.5

print("all tests pass")