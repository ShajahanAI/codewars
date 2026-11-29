# https://www.codewars.com/kata/5881460c780e0dd207000084/train/python

# Passed

def spot_diff(s1, s2):
    result = []
    for idx in range(len(s1)):
        if s1[idx] != s2[idx]:
            result.append(idx)
    
    return result

output = spot_diff('abcdefg', 'abcqetg')
print(output)