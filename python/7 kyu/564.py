# https://www.codewars.com/kata/55a89dd69fdfb0d5ce0000ac/train/python

# Passed

def types(x):
    result = str(type(x)).split("'")[-2]
    return result

output = types(10)
print(output)