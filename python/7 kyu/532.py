# https://www.codewars.com/kata/5729fa716c7d26dc84000040/train/python

# Passed

def list_lower_case(lst):
    result = []
    for elem in lst:
        if type(elem) == str:
            elem = elem.lower()
        
        result.append(elem)
    
    return result

output = list_lower_case([1, 'Green'])
print(output)