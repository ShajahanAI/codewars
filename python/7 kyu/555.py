# https://www.codewars.com/kata/5b2a10fe9e40b9b43d00008c/train/python

# Passed

def minutes_to_text(minutes: int) -> str:
    months = minutes // (60 * 24 * 28)
    minutes -= months * 60 * 24 * 28
    
    weeks = minutes // (60 * 24 * 7)
    minutes -= weeks * 60 * 24 * 7
    
    days = minutes // (60 * 24)
    minutes -= days * 60 * 24
    
    hours = minutes // 60
    minutes -= hours * 60
    
    time_unit_to_val_list = zip(["month", "week", "day", "hour", "minute"], [months, weeks, days, hours, minutes])
    phrases = []
    for time_unit_to_val in time_unit_to_val_list:
        time_unit, val = time_unit_to_val
        
        if val == 0:
            continue
        elif val > 1:
            time_unit += "s"
        
        phrase = f"{val} {time_unit}"
        phrases.append(phrase)
    
    result = " ".join(phrases)
    return result

output = minutes_to_text(52874)
print(output)