# https://www.codewars.com/kata/592e830e043b99888600002d/train/python

# Passed

from string import ascii_lowercase

def encode(message, key):
    alphabet_to_number_dict = {
        alphabet: position for position, alphabet in enumerate(ascii_lowercase, start=1)
    }
    
    result = [alphabet_to_number_dict[alphabet.lower()] for alphabet in message]
    key_digits = list(map(int, str(key)))
    for idx, number in enumerate(result):
        simplified_idx = idx % len(key_digits)
        result[idx] = number + key_digits[simplified_idx]
    
    return result

output = encode("masterpiece", 1939)
print(output)