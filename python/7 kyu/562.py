# https://www.codewars.com/kata/5c3433a4d828182e420f4197/train/python

# Passed

def reverse(a):
    string_lengths = [len(string) for string in a]
    reversed_combined_string = "".join(a)[::-1]
    result = []
    start_idx, end_idx = 0, 0
    for string_length in string_lengths:
        end_idx += string_length  
        result.append(reversed_combined_string[start_idx:end_idx])
        start_idx += string_length
    
    return result

output = reverse(["?kn", "ipnr", "utotst", "ra", "tsn", "iksr", "uo", "yer", "ofebta", "eote", "vahu", "oyodpm", "ir", "hsyn", "amwoH"])
print(output)