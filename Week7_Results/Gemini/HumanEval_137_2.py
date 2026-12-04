def compare_one(a, b):
    """
    Create a function that takes integers, floats, or strings representing
    real numbers, and returns the larger variable in its given variable type.
    Return None if the values are equal.
    Note: If a real number is represented as a string, the floating point might be . or ,

    compare_one(1, 2.5) ➞ 2.5
    compare_one(1, "2,3") ➞ "2,3"
    compare_one("5,1", "6") ➞ "6"
    compare_one("1", 1) ➞ None
    """
    val_a = float(a.replace(",", ".")) if isinstance(a, str) else float(a)
    val_b = float(b.replace(",", ".")) if isinstance(b, str) else float(b)
    if val_a == val_b:
        return None
    return a if val_a > val_b else b