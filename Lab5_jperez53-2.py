"""This program is the 2-player game Pick Up Sticks, where the players take turns picking up sticks until the winner picks up the final stick.
    Pick Up Sticks
    Author: Julian Perez
    Date: 09/22/2025
"""

max_take_sticks = 4
min_take_sticks = 1
total_sticks = 13
current_player = 1
player1_wins = 0
player2_wins = 0
take_sticks = 0
play_again = "Y"

print(f'\n         WELCOME TO PICK UP STICKS.\n\nThis is a two player game where you take turns picking up 1 to 4 sticks.')
print(f'Whoever picks up the last remaining stick wins. \nBest of luck to both players!')
print(f"\n\nThere are currently {total_sticks} sticks left.\n")

while play_again == "Y":
    while total_sticks > 0:
        print(f'Player {current_player}')
        take_sticks = int(input("How many sticks do you want? "))
        if take_sticks < min_take_sticks or take_sticks > max_take_sticks or (total_sticks - take_sticks) < 0:
            print(f'You cannot take {take_sticks} sticks.\n')
            #I originally had separate elifs for each condition above with unique outputs, but condensing them made the program more concise.
        else:
            total_sticks = total_sticks - take_sticks
            if total_sticks == 1:
                print(f'\nThere is {total_sticks} stick left.\n')
            else:
                print(f'\nThere are {total_sticks} sticks left.\n')
            if total_sticks == 0:
                break
            elif current_player == 1:
                current_player = 2
            elif current_player == 2:
                current_player = 1
    print(f'Player {current_player} wins!\n')

    #I added a tracker to keep score if players continually go through rounds.
    if current_player == 1:
        player1_wins += 1
    else:
        player2_wins += 1
    print(f'Player 1 Wins: {player1_wins}\nPlayer 2 Wins: {player2_wins}\n')

    play_again = (input("Would you like to play again? Y for yes, input any other key to quit. ")).capitalize()
    if play_again != "Y":
        break

    #I wanted to allow more player freedom, so I allowed players to choose how many sticks to start with upon repeat rounds.
    print(f'\nI will allow you to choose how many sticks you would like to start with this time.')
    while total_sticks < 13:
        print('\nPlease start with at least 13 sticks.')
        total_sticks = int(input('How many sticks do you want in the pile this time? '))
    current_player = 1
    print("")

print(f'\n          THANK YOU FOR PLAYING PICK UP STICKS!\n')