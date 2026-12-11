def most_common_word(text):
    # 1. lowercase + split into words
    split_text = text.lower().split()
    word_frequency = {}
    # 2. count each word (dict)
    for word in split_text:
        word_frequency[word] = word_frequency.get(word, 0) + 1
    # 3. return the most common one
    most_frequent_word = None
    mfw_count = 0
    for word, frequency in word_frequency.items():
        if frequency > mfw_count:
            most_frequent_word = word
            mfw_count = frequency
        
    return  most_frequent_word


# tests
assert most_common_word(
    "the moon and the stars and the sun"
) == "the"
assert most_common_word(
    "Moon moon MOON star"
) == "moon"
assert most_common_word("") is None
print("all tests pass")