def is_palindrome(word):
    return word.lower() == word.lower()[::-1]

# tests
assert is_palindrome("level") is True
assert is_palindrome("Racecar") is True
assert is_palindrome("rocket") is False
assert is_palindrome("a") is True
assert is_palindrome("") is True
print("all tests pass")