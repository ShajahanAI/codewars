# https://www.codewars.com/kata/58b42c98f4cdd62f45000c6e/python

# Passed

def running(lst, fn):
    result = [lst[0]]
    for num in lst[1:]:
        result.append(fn(result[-1], num))
    
    return result

output = running([1, 1, 1, 1], lambda arg1, arg2: arg1 + arg2)
print(output)