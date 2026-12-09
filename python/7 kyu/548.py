# https://www.codewars.com/kata/57ced2c1c6fdc22123000316/train/python

# Passed

def num_obj(s):
    result = []
    for num in s:
        character = chr(num)
        element = {
            str(num): character
        }
        
        result.append(element)
    
    return result

output = num_obj([101, 121, 110, 113, 113, 103])
print(output)