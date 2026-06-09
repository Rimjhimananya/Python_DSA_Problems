# Detect operational activity spikes. Find numbers in a time series larger than both their immediate left and right neighbors.

arr = [5, 10, 20, 15, 25, 20]

def count_member(arr):
    result = []

    for i in range(1,len(arr)-1):
        if arr[i] > arr[i-1] and arr[i] > arr[i+1]:
            result.append(arr[i])

    return result

print(count_member(arr))

# or 

# def count_peaks(arr):
#     count = 0
#     for i in range(1, len(arr) - 1):
#         if arr[i] > arr[i-1] and arr[i] > arr[i+1]:
#             count += 1
#     return count