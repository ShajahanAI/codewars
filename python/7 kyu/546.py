# https://www.codewars.com/kata/5558cc216a7a231ac9000022/train/python

# Passed

from collections import defaultdict

def duplicates(arr):
    counter_dict = defaultdict(int)
    result = []
    for elem in arr:
        if counter_dict[elem] >= 1 and elem not in result:
            result.append(elem)
            
        counter_dict[elem] += 1
    
    return result

output = duplicates([1, 2, 4, 4, 3, 3, 1, 5, 3, '5'])
print(output)