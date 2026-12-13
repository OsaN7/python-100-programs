names = ["Asha", "Bikash", "Chandra"]
scores = [90, 72, 85]

ranked = sorted(zip(names, scores), key=lambda pair: -pair[1])
for rank, (name, score) in enumerate(ranked, start=1):
    print(rank, name, score)

print(dict(zip(names, scores)))
unzipped_names, unzipped_scores = zip(*ranked)
print(unzipped_names, unzipped_scores)
