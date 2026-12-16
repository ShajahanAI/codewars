# https://www.codewars.com/kata/5ae1dcde9c0e489ae00019fc/train/python

# Passed

from math import log10

def determine_base(log_func):
    result = 8**(1/log_func(8))
    return result

output = determine_base(log10)
print(output)