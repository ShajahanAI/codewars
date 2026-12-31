# https://www.codewars.com/kata/5a1cb5406975987dd9000028/train/python

# Passed

def sort_array(a):
    odd_nums, even_nums = [], []
    odd_num_indices, even_num_indices = [], []
    for idx, num in enumerate(a):
        if num % 2 == 0:
            even_num_indices.append(idx)
            even_nums.append(num)
        else:
            odd_nums.append(num)
            odd_num_indices.append(idx)
    
    result = [None] * len(a)
    odd_nums.sort()
    even_nums.sort(reverse=True)
    
    for idx_to_place, num in zip(odd_num_indices + even_num_indices, odd_nums + even_nums):
        result[idx_to_place] = num
    
    return result

output = sort_array([5, 3, 2, 8, 1, 4, 11])
print(output)