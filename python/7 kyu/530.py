# https://www.codewars.com/kata/582c42e0f000e54a7d000086/train/python

# Passed

def danspower(n: int, p: int) -> int:
    power_val = n ** p
    result = power_val if power_val % 2 == 0 else round(power_val / 10) * 10
    return result

output = danspower(7, 2)
print(output)