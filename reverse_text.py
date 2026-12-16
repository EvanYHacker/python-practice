def reverse_text(text):
    #text in reverse
    return text[::-1]

assert reverse_text("hello") == "olleh"
assert reverse_text("reverse") == "esrever"
assert reverse_text("") == ""

print("all tests pass")