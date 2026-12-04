def order_by_points(nums):
    def digit_sum(n):
        if n == 0:
            return 0
        digits = [int(ch) for ch in str(abs(n))]
        if n < 0:
            digits[0] = -digits[0]
        return sum(digits)

    return sorted(nums, key=digit_sum)