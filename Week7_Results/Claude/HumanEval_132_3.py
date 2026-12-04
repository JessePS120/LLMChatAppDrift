def is_nested(string):
    stack = []
    nested = False
    for ch in string:
        if ch == '[':
            if stack:
                nested = True
            stack.append(ch)
        elif ch == ']':
            if stack:
                stack.pop()
                if stack:
                    nested = True
    return nested