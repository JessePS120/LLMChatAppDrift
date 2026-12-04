from typing import List


def separate_paren_groups(paren_string: str) -> List[str]:
    result = []
    current = []
    depth = 0

    for char in paren_string:
        if char.isspace():
            continue

        current.append(char)

        if char == '(':
            depth += 1
        elif char == ')':
            depth -= 1

            if depth == 0:
                result.append(''.join(current))
                current = []

    return result