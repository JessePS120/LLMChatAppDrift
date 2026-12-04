def is_nested(string):
    stack = []
    best = 0
    for ch in string:
        if ch == '[':
            stack.append(ch)
            best = max(best, len(stack))
        elif ch == ']':
            if stack:
                stack.pop()
    return best >= 2 and any(
        string[i:j+1].count('[') == string[i:j+1].count(']') and string[i:j+1].count('[') >= 0
        for i in range(len(string)) for j in range(i, len(string))
        if string[i] == '[' and string[j] == ']' and _nested_valid(string[i:j+1])
    )


def _nested_valid(s):
    depth = 0
    max_depth = 0
    for ch in s:
        if ch == '[':
            depth += 1
            max_depth = max(max_depth, depth)
        else:
            depth -= 1
            if depth < 0:
                return False
    return depth == 0 and max_depth >= 2