# https://www.codewars.com/kata/5566b0dd450172dfc4000005/train/python

# Passed

from collections import defaultdict

def length_of_sequence(arr,n):
    num_to_indices_dict = defaultdict(list)
    for idx, num in enumerate(arr):
        num_to_indices_dict[num].append(idx)
        
        if len(num_to_indices_dict[n]) > 2:
            break
    
    indices_with_n = num_to_indices_dict[n]
    if len(indices_with_n) != 2:
        return 0
    
    first_idx, last_idx = indices_with_n
    result = last_idx - first_idx + 1
    return result

output = length_of_sequence([-7, 5, 0, 2, 9, 5], 5)
print(output)