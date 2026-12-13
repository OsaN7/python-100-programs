def majority(nums):
    candidate, count = None, 0
    for n in nums:
        if count == 0:
            candidate = n
        count += 1 if n == candidate else -1
    return candidate

print(majority([2, 2, 1, 1, 1, 2, 2]))
