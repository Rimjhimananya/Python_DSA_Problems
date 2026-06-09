nested = [1, [2, 3], [[4], 5]]

def flatten_list(nested):
    flat = []

    def helper(sublist):
        for item in sublist:
            if isinstance(item,list):
                helper(item)
            else:
                flat.append(item)
    helper(nested)
    return flat
print(flatten_list(nested))