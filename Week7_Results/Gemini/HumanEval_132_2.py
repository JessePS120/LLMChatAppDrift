def is_nested(string):
    '''
    Create a function that takes a string as input which contains only square brackets.
    The function should return True if and only if there is a valid subsequence of brackets 
    where at least one bracket in the subsequence is nested.

    is_nested('[[]]') ➞ True
    is_nested('[]]]]]]][[[[[]') ➞ False
    is_nested('[][]') ➞ False
    is_nested('[]') ➞ False
    is_nested('[[][]]') ➞ True
    is_nested('[[]][[') ➞ True
    '''
    stage = 0
    for ch in string:
        if stage == 0 and ch == '[':
            stage = 1
        elif stage == 1 and ch == '[':
            stage = 2
        elif stage == 2 and ch == ']':
            stage = 3
        elif stage == 3 and ch == ']':
            return True
    return False