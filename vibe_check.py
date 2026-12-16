def vibe_check(score):
    if score is None or score < 5:
        return "😴"
    elif score < 8:
        return "👍"
    else:
        return "🔥"

assert vibe_check(10) == "🔥"
assert vibe_check(8) == "🔥"
assert vibe_check(6) == "👍"
assert vibe_check(None) == "😴"
assert vibe_check(5) == "👍"
assert vibe_check(2) == "😴"

print("all tests pass")