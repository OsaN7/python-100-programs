n = int(input("Enter a number: "))
while n >= 10:
    n = sum(int(d) for d in str(n))
print("Digital root:", n)
