# https://www.codewars.com/kata/6b21402b4ffa1963f6782f97/train/python

# Passed

def flip_pairs(nums):
    result = []
    pair_number = 1
    for num_idx in range(0, len(nums), 2):
        if pair_number % 2 == 1:
            indices_to_append = [num_idx + 1, num_idx]
        else:
            indices_to_append = [num_idx, num_idx + 1]
        
        for index in indices_to_append:
            if index < len(nums):
                result.append(nums[index])
        
        pair_number += 1
    
    return result

output = flip_pairs([15, 6, 3, 19, 4, 2, 103])
print(output)