# https://www.codewars.com/kata/565ce4ab24ef4aee6a000074/train/python

# Passed

def is_matching(st, st1, st2): 
    print(st,"|", st1, "|", st2)
    available_characters_to_count_dict = dict()
    for char in st1 + st2:
        if len(char.strip()) == 0: 
            continue
        
        char = char.lower()
        if char not in available_characters_to_count_dict:
            available_characters_to_count_dict[char] = 0
        
        available_characters_to_count_dict[char] += 1
    
    result = True
    for char in st:
        if len(char.strip()) == 0:
            continue
        
        char = char.lower()
        if char not in available_characters_to_count_dict:
            # char is not available
            result = False
            break
        
        if available_characters_to_count_dict[char] <= 0:
            # no more characters remaining
            result = False
            break
        
        available_characters_to_count_dict[char] -= 1
    
    # checking if all characters are used
    for available_character in available_characters_to_count_dict:
        if available_characters_to_count_dict[available_character]:
            result = False
            break
    
    return result

output = is_matching("impressionistic", "isis isi", "precomnt")
print(output)