def to_pig_latin(word):
    if word[0].lower() in "aeiou":
        return word + "way"
    return word[1:] + word[0] + "ay"

sentence = input("Enter a sentence: ")
print(" ".join(to_pig_latin(w) for w in sentence.split()))
