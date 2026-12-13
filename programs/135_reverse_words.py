sentence = input("Enter a sentence: ")
print("Words reversed:   ", " ".join(reversed(sentence.split())))
print("Each word flipped:", " ".join(w[::-1] for w in sentence.split()))
