def rob(nums):
    take, skip = 0, 0
    for n in nums:
        take, skip = skip + n, max(take, skip)
    return max(take, skip)

print(rob([2, 7, 9, 3, 1]))
