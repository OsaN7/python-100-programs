import statistics

data = [int(x) for x in input("Enter numbers: ").split()]
print("Mean:", statistics.mean(data))
print("Median:", statistics.median(data))
print("Std dev:", round(statistics.pstdev(data), 3))
