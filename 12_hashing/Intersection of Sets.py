# Identify common user identifiers existing across two isolated product event tables without scanning raw elements repeatedly

a = [1, 2, 2, 1]
b = [2, 2, 3]

def check(a,b):
    s1 = set(a)
    s2 = set(b)

    return(list(s1.intersection(s2)))

print(check(a,b))

# or 

# def check(a,b):
#     result = []

#     for i in a:
#         if i in b:
#             result.append(i)

#     return set(result)

# print(check(a,b))
