# An incremental system generates sequence IDs from 1 to n . One batch contains a single missing ID.
# Find it using math properties.

ids = [1, 2, 3, 5, 6] 
n = 6

def find_missing_element(ids,n):
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(ids)
    
    return expected_sum - actual_sum

print(find_missing_element(ids,n))