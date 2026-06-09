# Extract unique alphanumeric tokens from unstructured logging entries, ignoring variations in uppercase or lowercase formats.


log = "Error: System failure. ERROR observed."

def tokenizer(log):
    import re

    cleaned = re.sub(r'[^\w]', ' ', log.lower())
    token = cleaned.split()
    return set(token)

print(tokenizer(log))