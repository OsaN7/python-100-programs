import re

text = input("Paste some text: ")
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
print(f"Sentences: {len(sentences)}")
