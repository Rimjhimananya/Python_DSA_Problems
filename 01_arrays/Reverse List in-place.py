# def reverse_string(str):
#     left , right = 0 , len(str) - 1
    
#     while left < right:
#         str[left], str[right] = str[right],str[left]
#         left += 1
#         right -= 1
#     return str
    
# print(reverse_string([10, 20, 30, 40, 50]))


# using build in function

def reverse_string(str):
    return str[::-1]
    
print(reverse_string([10, 20, 30, 40, 50]))