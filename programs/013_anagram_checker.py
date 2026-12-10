a = input("First word: ").replace(" ", "").lower()
b = input("Second word: ").replace(" ", "").lower()
print("Anagrams!" if sorted(a) == sorted(b) else "Not anagrams.")
