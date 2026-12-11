# https://www.codewars.com/kata/55edaba99da3a9c84000003b/train/python

# Passed

def divisible_by(numbers, divisor):
    result = list(filter(lambda num: num % divisor == 0, numbers))
    return result

output = divisible_by([1,2,3,4,5,6], 3)
print(output)