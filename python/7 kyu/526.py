# https://www.codewars.com/kata/5904d222e1bfd3354e000026/train/python

# Passed

def remove_duplication(arr: list[int]) -> list[int]:
    num_to_count_dict = dict()
    for num in arr:
        if num not in num_to_count_dict:
            num_to_count_dict[num] = 0
        
        num_to_count_dict[num] += 1
    
    result = []
    for num in arr:
        num_count = num_to_count_dict[num]
        if num_count == 1:
            result.append(num)
    
    return result

output = remove_duplication([1, 2, 3, 2, 4, 6, 2, 6, 7])
print(output)