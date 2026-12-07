def longest_streak(results):
    longest = 0
    streak = 0
    for result in results:
        if result:
            streak += 1
            longest = max(longest, streak)
        else:
            streak = 0
    return longest


assert longest_streak(
    [True, True, False, True, True, True]
) == 3
assert longest_streak([False, False]) == 0
assert longest_streak([]) == 0
print("all tests pass")

