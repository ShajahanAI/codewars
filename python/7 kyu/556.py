# https://www.codewars.com/kata/575690ee34a34efb37001796/train/python

# Passed

def multiple_split(string, delimiters=[]):
    for delimiter in delimiters:    
        string = " ".join(string.split(delimiter))
    
    result = []
    if delimiters:
        result = [val for val in string.split(" ") if val]
    elif string:
        result.append(string)
    
    return result

output = multiple_split('(1+2)*6-3^9', ['+', '-', '(', ')', '^', '*'])
print(output)