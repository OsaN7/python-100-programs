import re
from collections import Counter

text = input("Paste some text: ")
words = re.findall(r"[A-Za-z']+", text.lower())
if words:
    print("Words:", len(words))
    print("Unique words:", len(set(words)))
    print("Average word length:", round(sum(map(len, words)) / len(words), 2))
    print("Longest word:", max(words, key=len))
    print("Most common:", Counter(words).most_common(3))
else:
    print("No words found.")
