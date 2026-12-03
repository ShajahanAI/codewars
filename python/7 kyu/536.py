# https://www.codewars.com/kata/51675d17e0c1bed195000001/train/python

# Passed

def solution(digits):
    options = [int(digits[idx:idx+5]) for idx in range(len(digits))]
    result = max(options)
    return result

output = solution('1234567898765')
print(output)