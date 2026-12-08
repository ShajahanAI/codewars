# https://www.codewars.com/kata/596776fbb4f24d0d82000141/train/python

# Passed

def f(x, a, b, c): 
    values = [a, b, c]
    x_idx = values.index(x)
    
    result = values[x_idx + 1] if x_idx <= 1 else values[0]
    return result

output = f(3, 3, 4, 5)
print(output)