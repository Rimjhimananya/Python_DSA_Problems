# Isolate items that appear exactly once in a stream where all other elements occur in pairs

s = [4, 1, 2, 1,1]

# def check(s):
    
#     from collections import Counter
#     counts = Counter(s)
#     result = []
#     for i in counts:
#         if counts[i] == 1:
#             result.append(i)
#     return result
# print(check(s))

# or using XOR fucntion 

def check(s):
    result = 0
    for num in s:
        result ^= num # XOR operation cancels duplicates
    return result
print(check(s))
