from collections import defaultdict

words = ["listen", "silent", "enlist", "google", "gogole", "cat", "act", "tac"]
groups = defaultdict(list)
for word in words:
    groups["".join(sorted(word))].append(word)
for group in groups.values():
    print(group)
