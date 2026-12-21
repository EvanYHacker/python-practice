from datetime import date

def days_until(target, today):
    return (target - today).days

# tests
print(days_until(date(2027, 1, 1), date.today()))

assert days_until(
    date(2027, 1, 1), date(2026, 12, 21)
) == 11
assert days_until(
    date(2026, 12, 21), date(2026, 12, 21)
) == 0
assert days_until(
    date(2026, 12, 1), date(2026, 12, 21)
) == -20
print("all tests pass")
