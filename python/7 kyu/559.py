# https://www.codewars.com/kata/564fa92d1639fbefae00009d/train/python

# Passed

def factors(x):
    if type(x) != int or x < 1:
        return -1
    
    result = []
    for num in range(x + 1, 0, -1):
        if x % num == 0:
            result.append(num)
    
    return result

output = factors(54)
print(output)