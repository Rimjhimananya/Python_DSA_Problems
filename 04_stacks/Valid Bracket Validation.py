# Validate if a nested configuration object format (like JSON schema metadata tags) is structured properly with matching closing braces.
# used LIFO LAST IN FIRST OUT


c = "{[]}"

def check(c):

    stack = []
    mapping = {"]":"[","}":"{",")":"("}

    for char in c:
        if char in mapping:
            top_element = stack.pop() if stack else '#'
            if mapping[char] != top_element:
                return False
        else:
            stack.append(char)
    return len(stack) == 0

print(check(c))