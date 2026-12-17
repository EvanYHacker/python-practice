def is_palindrome(word):
    return word.lower() == word.lower()[::-1]

# tests
assert is_palindrome("level") is True
assert is_palindrome("Racecar") is True
assert is_palindrome("rocket") is False
assert is_palindrome("a") is True
assert is_palindrome("") is True
print("all tests pass")



def is_palindrome_second_check(word):
    w = word.lower()
    left = 0
    right = len(w) - 1
    while left < right:
        if w[left] != w[right]:
            return False
        left += 1
        right -= 1
    return True

# tests
assert is_palindrome_second_check("wowow") is True
assert is_palindrome_second_check("Level") is True
assert is_palindrome_second_check("how") is False
assert is_palindrome_second_check("ab") is False
assert is_palindrome_second_check("a") is True
assert is_palindrome_second_check("") is True
print("all tests pass")