# Identify the index of the first character within an incoming queue message that does not repeat anywhere
# meaning find the unique element or first non repeating element?


s = "pipeline_execution"

def unique_element(s):
    chars = {}

    for i in s:
        chars[i] = chars.get(i,0) + 1

    for a , num in enumerate(s):
        if chars[num] == 1:
            return a
        
    return -1
print(unique_element(s))


