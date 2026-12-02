# https://www.codewars.com/kata/583af10620dda4da270000c5/train/python

# Passed

def merge_arrays(a, b):
    result = []
    shortest_length = min(len(a), len(b))
    for idx in range(shortest_length):
        result.append(a[idx])
        result.append(b[idx])
    
    result.extend(a[shortest_length:])
    result.extend(b[shortest_length:])
    
    return result

output = merge_arrays([1, 2, 3, 4, 5, 6, 7, 8], ['a', 'b', 'c', 'd', 'e'])
print(output)