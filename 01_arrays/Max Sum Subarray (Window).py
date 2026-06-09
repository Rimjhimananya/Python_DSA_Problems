# Calculate the peak aggregate metric across fixed continuous frames of sized chunks k .

s = [2, 1, 5, 1, 3, 2]
k = 3

def window_sum(s,k):
    max_sum = window_sum = 0
    window_start = 0

    for window_end in range(len(s)):
        window_sum += s[window_end]

        if window_end >= k -1:
            max_sum = max(max_sum,window_sum)
            window_sum -= s[window_start]
            window_start += 1
    return max_sum

print(window_sum(s,k))
