phrase = input("Enter a phrase: ")
print("".join(word[0].upper() for word in phrase.split()))
