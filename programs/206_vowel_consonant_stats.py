text = input("Enter some text: ")
letters = [c for c in text.lower() if c.isalpha()]
vowels = sum(c in "aeiou" for c in letters)
print(f"Letters: {len(letters)}")
print(f"Vowels: {vowels}")
print(f"Consonants: {len(letters) - vowels}")
if letters:
    print(f"Vowel share: {vowels / len(letters):.0%}")
