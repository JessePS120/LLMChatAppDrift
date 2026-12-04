def is_nested(string):
    opening = []
    closing = []
    for i, ch in enumerate(string):
        if ch == '[':
            opening.append(i)
        else:
            closing.append(i)
    closing.reverse()
    cnt = 0
    i = 0
    max_depth = 0
    for idx in opening:
        if i < len(closing) and idx < closing[i]:
            cnt += 1
            i += 1
        else:
            max_depth = max(max_depth, cnt)
            cnt = max(0, cnt - 1)
    max_depth = max(max_depth, cnt)
    return max_depth >= 2