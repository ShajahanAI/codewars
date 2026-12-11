# https://www.codewars.com/kata/590fd3220f05b4f1ad00007c/train/python

# Passed

def cool_string(s): 
    result = True
    is_before_char_lower = not s[0].islower()
    for char in s:
        if not char.isalpha():
            result = False
            break
        
        if is_before_char_lower:
            if char.islower():
                result = False
                break
        else:
            if char.isupper():
                result = False
                break
        
        is_before_char_lower = not is_before_char_lower
    
    return result

output = cool_string("aQwFdA")
print(output)