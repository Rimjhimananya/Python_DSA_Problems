# Filter out an invalid tracking element or system sentinel flag completely from an array in-place, returning the new sequence length.

items = [3, 2, 2, 3]
target = 3

def remove_element(items,target):
    result = []

    for i in items:
        if i != target:
            result.append(i)
    return result
print(remove_element(items,target))

# using pointer to solve the question

# def remove_element(arr, val):
#     pointer = 0
#     for i in range(len(arr)):
#         if arr[i] != val:
#             arr[pointer] = arr[i]
#             pointer += 1
#     return pointer
# print(remove_element(items,target))


