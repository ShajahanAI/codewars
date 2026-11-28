# https://www.codewars.com/kata/65127302a5de2b11c940973d/train/python

# Passed

def swap_cards(n1, n2):
    pauls_digits = list(str(n1))
    opponent_digits = list(str(n2))
    
    idx_to_switch = 1 if int(pauls_digits[1]) < int(pauls_digits[0]) else 0
    
    pauls_digits[idx_to_switch], opponent_digits[0] = opponent_digits[0], pauls_digits[idx_to_switch]
    form_number = lambda str_digits: int("".join(str_digits))
    
    pauls_number = form_number(pauls_digits)
    opponent_number = form_number(opponent_digits)
    
    result = pauls_number > opponent_number
    return result

output = swap_cards(41, 98)
print(output)