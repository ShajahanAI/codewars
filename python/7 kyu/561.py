# https://www.codewars.com/kata/5865a75da5f19147370000c7/train/python

# Passed

def add_arrays(array1, array2): 
    if len(array1) != len(array2):
        raise Exception("Input arguments are not of equal length")
    
    result = list(map(lambda val_1_val_2: val_1_val_2[0] + val_1_val_2[1], zip(array1, array2)))
    return result

output = add_arrays([1, 2], [4, 5])
print(output)