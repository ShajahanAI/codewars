# https://www.codewars.com/kata/57b68bc7b69bfc8209000307/train/python

# Passed

def average(scores):
    result = round(sum(scores)/len(scores))
    return result

output = average([5, 25, 50, 75])
print(output)