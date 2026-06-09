# Cleanse an ordered list of record IDs by removing duplicates in-place such that unique items reside at the front

arr = [1, 1, 2, 2, 3, 4, 4]

def remove_duplicate(records):
    result =[]

    for i in range(len(arr)-1):
        if arr[i] not in result:
            result.append(arr[i])
    return result

print(remove_duplicate(arr))