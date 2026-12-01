# https://www.codewars.com/kata/59c0cdbd5fb133c82b00007d/train/python

# Passed

def ensure_even(n):
    n = int(n)
    addendum = 1 if n > 0 else -1
    result = n + addendum if n % 2 == 1 else n
    return result

output = ensure_even(1)
print(output)