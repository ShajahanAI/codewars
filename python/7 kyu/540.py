# https://www.codewars.com/kata/6097a9f20d32c2000d0bdb98/train/python

# Passed

def i(word):
    result = "i" + word
    vowels = set("aeiou")
    vowel_count = sum(1 if char in vowels else 0 for char in word.lower()) 
    consonant_count = len(word) - vowel_count
    if word.startswith("I") or vowel_count >= consonant_count or word[0].islower():
        result = "Invalid word"
    
    return result

output = i('Phone')
print(output)