# https://www.codewars.com/kata/535474308bb336c9980006f2/train/python

# Passed

def greet(name): 
    result = "Hello {name}!".format(name=name.title())
    return result

output = greet('riley')
print(output)