# https://www.codewars.com/kata/57a1ae8c7cb1f31e4e000130/train/python

# Passed

def get_min_max(seq): 
    min_val, max_val = min(seq), max(seq)
    result = (min_val, max_val)
    return result

output = get_min_max([2, 1])
print(output)