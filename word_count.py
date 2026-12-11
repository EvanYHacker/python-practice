sentence = "I love learning"

def word_count(text):
    return len(text.split()) 
    #defaults to splitting on spaces

print(word_count(sentence))
print(word_count("my favorite thing to do is to learn languages"))


