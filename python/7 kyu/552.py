# https://www.codewars.com/kata/573b216f5328ffcd710013b3/train/python

# Passed

def lose_weight(gender, weight, duration):
    if gender not in ('M', 'F'):
        return 'Invalid gender'
    elif weight <= 0:
        return 'Invalid weight'
    elif duration <= 0:
        return 'Invalid duration'
    

    weight = round(weight, 1)
    duration = round(duration)
    
    new_weight_percentage = 0.988 if gender == 'F' else 0.985
    result = round((new_weight_percentage ** duration) * weight, 1)
    return result

output = lose_weight('M', 250, 5)
print(output)