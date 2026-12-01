players = input("How many players between 2 and 6: ")
player_tries = 3
total = 0
best_total = 0
best_name = ""
above_40 = 0

while not players.isdigit() or 2 > int(players) or 6 < int(players):
    players = input("How many players between 2 and 6: ")

players = int(players)

for player in range(players):

    # new player, scoreboard back to zero
    total = 0

    player_name = input("Enter the player name: ").title()
    while player_name.replace(" ","").isdigit():
        player_name = input("Enter the player name: ").title()

    for player_try in range(player_tries):
        player_score = input("Enter the player score: ")

        while not player_score.isdigit() or int(player_score) < 0 or 60 < int(player_score):
            player_score = input("Enter the player score (0-60): ")

        player_score = int(player_score)

        # add this round to the player's total
        total += player_score

    # (a) total and average of this player
    average = total / player_tries
    print(f"{player_name}: total {total}, average {average:.2f}")

    # (b) keep the best player so far
    if total > best_total:
        best_total = total
        best_name = player_name

    # (c) count players with average above 40
    if average > 40:
        above_40 += 1

print("")
print(f"Winner: {best_name} ({best_total})")
print(f"Players above 40: {above_40}")