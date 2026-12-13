# https://www.codewars.com/kata/59759761e30a19cfe1000024/train/python

# Passed

def aa_percentage(protein_sequence, amino_acid_codes=["A", "I", "L", "M", "F", "W", "Y", "V"]):
    total_amino_acids = len(protein_sequence)
    amino_acid_code_to_count_dict = dict()
    for amino_acid_code in protein_sequence:
        if amino_acid_code not in amino_acid_code_to_count_dict:
            amino_acid_code_to_count_dict[amino_acid_code] = 0
        
        amino_acid_code_to_count_dict[amino_acid_code] += 1
    
    result = 0
    for amino_acid_code in amino_acid_codes:
        amino_acid_count = amino_acid_code_to_count_dict.get(amino_acid_code, 0)
        result += (amino_acid_count / total_amino_acids) * 100
    
    result = round(result)
    return result

output = aa_percentage("MSRSLLLRFLLFLLLLPPLP", ["M", "L"])
print(output)