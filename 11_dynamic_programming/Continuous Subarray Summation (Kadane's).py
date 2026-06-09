nums =  [-2, 1, -3, 4, -1, 2, 1, -5, 4]

def max_sub_array(nums):
    max_so_far = nums[0]
    current_max = nums[0]

    for num in nums[1:]:
        current_max = max(num, current_max + num)
        max_so_far = max(max_so_far, current_max)

    return max_so_far

print(max_sub_array(nums))
