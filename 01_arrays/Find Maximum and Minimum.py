# find max and min without using build in function

metrics = [14, 3, 27, 8, 42, 11]

# print(max(metrics))
# print(min(metrics))


def find_min_max(arr):
    if not arr:
        return None
    minimum = maximum = arr[0]
    for num in arr[1:]:
        if num < minimum:
            minimum = num
        elif num > maximum:
            maximum = num
    return (minimum, maximum)

print(find_min_max(metrics))