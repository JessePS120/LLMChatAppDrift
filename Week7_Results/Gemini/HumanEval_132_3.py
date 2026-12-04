def is_nested(string):
    open_indices = []
    close_indices = []
    for i, ch in enumerate(string):
        if ch == '[':
            open_indices.append(i)
        else:
            close_indices.append(i)
    n_close = len(close_indices)
    c_ptr = 0
    for idx in range(len(open_indices) - 1):
        inner_open = open_indices[idx + 1]
        while c_ptr < n_close and close_indices[c_ptr] <= inner_open:
            c_ptr += 1
        if n_close - c_ptr >= 2:
            return True
    return False