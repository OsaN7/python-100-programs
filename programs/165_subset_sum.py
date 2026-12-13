def can_sum(nums, target):
    reachable = {0}
    for n in nums:
        reachable |= {r + n for r in reachable if r + n <= target}
    return target in reachable

print(can_sum([3, 34, 4, 12, 5, 2], 9))
print(can_sum([3, 34, 4, 12, 5, 2], 30))
