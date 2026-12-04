def is_nested(string):
    stack = []
    best = 0
    for ch in string:
        if ch == '[':
            stack.append(ch)
            best = max(best, len(stack))
        elif ch == ']' and stack:
            stack.pop()
    return best >= 2