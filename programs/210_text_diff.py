import difflib

old = "the quick brown fox".split()
new = "the quick red fox jumps".split()

for line in difflib.unified_diff(old, new, "old", "new", lineterm=""):
    print(line)

ratio = difflib.SequenceMatcher(None, " ".join(old), " ".join(new)).ratio()
print(f"Similarity: {ratio:.0%}")
