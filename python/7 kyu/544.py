# https://www.codewars.com/kata/5a40fc7ce1ce0e34440000a3/train/python

# Passed

def is_dd(n):
    n_str = str(n)
    digit_to_count_dict = dict()
    for digit_str in n_str:
        digit = int(digit_str)
        if digit not in digit_to_count_dict:
            digit_to_count_dict[digit] = 0
        
        digit_to_count_dict[digit] += 1
    
    result = False
    for digit, count in digit_to_count_dict.items():
        if digit == count:
            result = True
            break
    
    return result

output = is_dd(30313)
print(output)