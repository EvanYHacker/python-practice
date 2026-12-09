def hottest_day(readings):
    hi_temp = None
    hi_day = None

    for day, temp in readings:
        if hi_temp is None or temp > hi_temp:
            hi_temp = temp
            hi_day = day
        
        
    return hi_day

week = [
    ("Mon", 61),
    ("Tue", 68),
    ("Wed", 59),
    ("Thu", 72),
    ("Fri", 65),
]

assert hottest_day(week) == "Thu"
assert hottest_day([("Sat", 50)]) == "Sat"
assert hottest_day([]) is None
print("all tests pass")
