# Push records containing a zero value placeholder to the end of a payload queue without changing the sequence of active items.


arr = [0, 1, 0, 3, 12]

def check(arr):
    default = 0

    for i in range(len(arr)):
        if arr[i] != 0 :
            arr[default] , arr[i] = arr[i],arr[default]
            default += 1
    return arr
print(check(arr))
            