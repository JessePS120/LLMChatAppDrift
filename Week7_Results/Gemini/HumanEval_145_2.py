def order_by_points(nums):
    def digit_sum(n):
        if n == 0:
            return 0
        s = str(abs(n))
        total = -int(s[0]) if n < 0 else int(s[0])
        for ch in s[1:]:
            total += int(ch)
        return total

    return sorted(nums, key=digit_sum)