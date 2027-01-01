# https://www.codewars.com/kata/60113ded99cef9000e309be3/train/python

# Passed

from collections import defaultdict

def separate_types(seq):
    result = defaultdict(list)
    for val in seq:
        result[type(val)].append(val)
    
    result = dict(result)
    return result

output = separate_types(['a', 1, 2, False, 'b'])
print(output)