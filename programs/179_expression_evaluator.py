import operator

OPS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}
PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2}

def tokenize(expr):
    tokens, number = [], ""
    for ch in expr:
        if ch.isdigit() or ch == ".":
            number += ch
        else:
            if number:
                tokens.append(number)
                number = ""
            if ch in "+-*/()":
                tokens.append(ch)
    if number:
        tokens.append(number)
    return tokens

def to_postfix(tokens):
    out, stack = [], []
    for t in tokens:
        if t in PRECEDENCE:
            while stack and stack[-1] in PRECEDENCE and PRECEDENCE[stack[-1]] >= PRECEDENCE[t]:
                out.append(stack.pop())
            stack.append(t)
        elif t == "(":
            stack.append(t)
        elif t == ")":
            while stack[-1] != "(":
                out.append(stack.pop())
            stack.pop()
        else:
            out.append(t)
    return out + stack[::-1]

def evaluate(expr):
    stack = []
    for t in to_postfix(tokenize(expr)):
        if t in OPS:
            b, a = stack.pop(), stack.pop()
            stack.append(OPS[t](a, b))
        else:
            stack.append(float(t))
    return stack[0]

print(evaluate("3 + 4 * (2 - 1) / 2"))
print(evaluate("(1 + 2) * (3 + 4)"))
