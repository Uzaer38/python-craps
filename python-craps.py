import random

while True:
    no_of_games = input("Enter the number of games: ")
    if not no_of_games.isdigit():
        print("The number of games must be an integer")
        continue
    if int(no_of_games) <= 0:
        print("The number of games must be greater than 0")
        continue
    break

no_of_games = int(no_of_games)

highest_rolls = 0
average_rolls = 0
most_common_roll = 0
no_of_wins = 0
no_of_losses = 0
total_rolls = []
total_roll_sums = []

for i in range(no_of_games):
    no_of_rolls = 0
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)
    no_of_rolls += 1
    roll_sum = d1 + d2
    total_roll_sums.append(roll_sum)
    if roll_sum == 2 or roll_sum == 3 or roll_sum == 12:
        no_of_losses += 1
    elif roll_sum == 7 or roll_sum == 11:
        no_of_wins += 1
    else:
        while True:
            d1 = random.randint(1, 6)
            d2 = random.randint(1, 6)
            no_of_rolls += 1
            total_roll_sums.append(d1 + d2)

            if d1 + d2 == 7:
                no_of_losses += 1
                break
            elif d1 + d2 == roll_sum:
                no_of_wins += 1
                break
    total_rolls.append(no_of_rolls)
    if no_of_rolls > highest_rolls:
        highest_rolls = no_of_rolls
    if i == 0 or no_of_rolls < lowest_rolls:
        lowest_rolls = no_of_rolls
        
average_rolls = sum(total_rolls) / no_of_games
most_common_roll = max(set(total_roll_sums), key=total_roll_sums.count)

print(f"Highest rolls: {highest_rolls}")
print(f"Lowest rolls: {lowest_rolls}")
print(f"Average rolls: {average_rolls}")
print(f"Most common roll: {most_common_roll}")
print(f"Average winning percentage: {(no_of_wins/no_of_games)*100}%")
print(f"Number of wins: {no_of_wins}")
print(f"Number of losses: {no_of_losses}")