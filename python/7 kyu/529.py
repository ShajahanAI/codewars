# https://www.codewars.com/kata/5863f97fb3a675d9a700003f/train/python

# Passed

def sum_ppg(player_one, player_two):
    result = player_one['ppg'] + player_two['ppg']
    return result

output = sum_ppg({ 'team': '76ers', 'ppg': 11.2 }, { 'team': 'bulls', 'ppg': 20.2 })
print(output)