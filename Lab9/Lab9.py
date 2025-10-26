from coin import Coin
def main():
    print("Welcome to Toss game")

    # create two coin objects
    player1_coin = Coin()
    player2_coin = Coin()

    # keep track of player score
    player1_score = 0
    player2_score = 0

    # ask if they want to play
    play_again = input("Do you want to play again: y/n?").lower()
    while play_again == "y":
         # both players toss
         player1_coin.toss()
         player2_coin.toss()
         side1 = player1_coin.get_side_up()
         side2 = player2_coin.get_side_up()

         print(f"\nplayer 1 tosses {side1}")
         print(f"player 2 tosses {side2}")
         # compare results
         if side1 == side2:
            print("Player 1 wins this round!")
            player1_score += 1
            player2_score -= 1
         else:
            print("Player 2 wins this round!")
            player2_score += 1
            player1_score -= 1

            # show scores after each round
            print("\nCurrent score: ")
            print(f"player1_score: {player1_score}")
            print(f"player2_score: {player2_score}")
            # ask if they want to play
            play_again = input("Do you want to play again: y/n?").lower()
        #overall results
    print("\n***** final score *****")
    print(f"player1_score: {player1_score}")
    print(f"player2_score: {player2_score}")

    if player1_score > player2_score:
        print("Player 1 is the winner!")
    elif player1_score < player2_score:
        print("Player 2 is the winner!")
    else:
        print("Draw!")
    print("*************")
    print("Game Over!")
if __name__ == "__main__":
    main()





