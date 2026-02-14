import random

def create_players(num_players):
    players = {}
    matches = {}
    for i in range(1, num_players + 1):
        ticket = random.sample(range(1, 21), 5)
        players[f"Player {i}"] = ticket
        matches[f"Player {i}"] = []
        print(f"Player {i} ticket: {ticket}")
    return players, matches

def draw_numbers():
    numbers = list(range(1, 21))
    random.shuffle(numbers)
    return numbers

def play_game(players, matches, numbers):
    for number in numbers:
        input("Press Enter to draw a number...")
        print("Number Drawn:", number)

        for player in players:
            if number in players[player]:
                matches[player].append(number)
                print(f"{player} got a match!")

                if len(matches[player]) == 5:
                    print(f"{player} wins with FULL HOUSE!")
                    print("Matched Numbers:", matches[player])
                    return True
    return False

def declare_winner(matches):
    max_match = 0
    winner = []

    for player in matches:
        if len(matches[player]) > max_match:
            max_match = len(matches[player])
            winner = [player]
        elif len(matches[player]) == max_match:
            winner.append(player)

    print("\nFinal Results:")
    for player in matches:
        print(f"{player} matched {len(matches[player])} numbers: {matches[player]}")

    if len(winner) == 1:
        print(f"\nWinner is {winner[0]} with {max_match} matches!")
    else:
        print(f"\nIt's a tie between: {', '.join(winner)} with {max_match} matches!")

def main():
    print("WELCOME TO TOMBOLA GAME")
    num_players = int(input("Enter number of players: "))
    players, matches = create_players(num_players)
    numbers = draw_numbers()
    full_house = play_game(players, matches, numbers)

    if not full_house:
        declare_winner(matches)

main()
