def pair_with_target_sum(nums, target):
    left, right = 0, len(nums) - 1
    # move the pointers until they meet
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return [left, right]
        elif total < target:
            left += 1      # need a bigger sum
        else:
            right -= 1     # need a smaller sum
    return [-1, -1]


print(pair_with_target_sum([1, 2, 3, 4, 6], 6))
print(pair_with_target_sum([2, 5, 9, 11], 11))
print(pair_with_target_sum([1, 2, 3], 10))