# https://www.codewars.com/kata/5c8bfa44b9d1192e1ebd3d15/train/python

# Passed

def warn_the_sheep(queue):
    for position in range(1, len(queue) + 1):
        if queue[-position] == "wolf":
            break
    
    result = "Pls go away and stop eating my sheep" if position == 1 else\
            f"Oi! Sheep number {position - 1}! You are about to be eaten by a wolf!"
    
    return result

output = warn_the_sheep(['sheep', 'sheep', 'sheep', 'sheep', 'sheep', 'wolf', 'sheep', 'sheep'])
print(output)