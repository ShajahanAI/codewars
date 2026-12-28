# https://www.codewars.com/kata/5aa1bcda373c2eb596000112/train/python

# Passed

def max_tri_sum(numbers):
    unique_numbers = list(set(numbers))
    unique_numbers.sort()
    
    result = sum(unique_numbers[-3:])
    return result

output = max_tri_sum([2,9,13,10,5,2,9,5])
print(output)