def combination_sum(candidates, target):
    candidates = sorted(candidates)
    results = []

    def backtrack(start, path, remaining):
        if remaining == 0:
            results.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            backtrack(i, path, remaining - candidates[i])
            path.pop()

    backtrack(0, [], target)
    return results

print(combination_sum([2, 3, 6, 7], 7))
print(combination_sum([2, 3, 5], 8))
