def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for c in s:
        if c in "([{":
            stack.append(c)
        elif c in pairs:
            if not stack or stack.pop() != pairs[c]:
                return False
    return not stack

for test in ["()[]{}", "(]", "([{}])", "((("]:
    print(f"{test:10} {is_valid(test)}")
