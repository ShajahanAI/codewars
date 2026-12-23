# https://www.codewars.com/kata/5a25ac6ac5e284cfbe000111/train/python

# Passed

def triangle(row):
    if len(row) == 1:
        return row
    
    pairs_to_new_colour_dict = {
        'RR': 'R', 
        'GG': 'G',
        'BB': 'B',
        'RG': 'B',
        'GR': 'B',
        'BG': 'R',
        'GB': 'R',
        'BR': 'G',
        'RB': 'G'
    }
    
    next_row = str()
    for idx in range(len(row)):
        if idx >= len(row) - 1:
            break
            
        colour_pair = row[idx:idx+2]
        new_colour = pairs_to_new_colour_dict[colour_pair]
        next_row += new_colour
    
    return triangle(next_row)

output = triangle('RBRGBRBGGRRRBGBBBGG')
print(output)