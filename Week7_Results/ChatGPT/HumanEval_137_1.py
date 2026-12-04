def compare_one(a, b):
    def to_float(value):
        return float(str(value).replace(",", "."))

    num_a = to_float(a)
    num_b = to_float(b)

    if num_a == num_b:
        return None

    return a if num_a > num_b else b