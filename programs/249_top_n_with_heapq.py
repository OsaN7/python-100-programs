import heapq

scores = {"Asha": 88, "Bikash": 95, "Chandra": 72, "Dev": 95, "Esha": 60, "Farid": 81}
print("Top 3:", heapq.nlargest(3, scores.items(), key=lambda kv: kv[1]))
print("Bottom 2:", heapq.nsmallest(2, scores.items(), key=lambda kv: kv[1]))
