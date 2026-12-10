from collections import Counter

text = input("Paste some text: ").lower()
words = [w.strip(".,!?;:") for w in text.split()]
for word, count in Counter(words).most_common(5):
    print(f"{word}: {count}")
