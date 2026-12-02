# https://www.codewars.com/kata/5a1060d3502672a75d00013d/train/python

# Passed

def can_still_win(table: dict[str, int], races_remaining: int) -> str:
    scores = list(table.values())
    current_maximum_score = max(scores)
    
    possible_winners = []
    for player in table:
        player_score = table[player]
        player_maximum_score = player_score + races_remaining * 25
        if player_maximum_score >= current_maximum_score:
            possible_winners.append(player)
    
    possible_winners.sort()
    if len(possible_winners) == 1:
        result = f"{possible_winners[0]} has already won the championship!"
    else:
        result = ", ".join(possible_winners[:-1]) + f" and {possible_winners[-1]} can still win the championship."
    
    return result

output = can_still_win({"Hamilton": 300, "Vettel": 275, "Bottas": 310, "Raikkonen": 260, "Verstappen": 175, "Ocon": 300}, 4)
print(output)