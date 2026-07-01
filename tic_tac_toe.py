def print_board(board):
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def check_winner(board, player):

    winning_combinations = [

        [0,1,2],
        [3,4,5],
        [6,7,8],

        [0,3,6],
        [1,4,7],
        [2,5,8],

        [0,4,8],
        [2,4,6]

    ]

    for combo in winning_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == player:
            return True

    return False


def board_full(board):
    return " " not in board


def player_move(board, player):

    while True:

        try:
            position = int(input(f"Player {player}, choose position (1-9): "))

            if position < 1 or position > 9:
                print("Choose number between 1 and 9.")
                continue

            if board[position-1] != " ":
                print("Position already occupied.")
                continue

            board[position-1] = player
            break

        except ValueError:
            print("Invalid input. Enter a number.")


def play_game():

    board = [" " for _ in range(9)]

    current_player = "X"

    while True:

        print_board(board)

        player_move(board, current_player)

        if check_winner(board, current_player):

            print_board(board)
            print(f"🎉 Player {current_player} Wins!")
            break

        if board_full(board):

            print_board(board)
            print("🤝 Match Draw!")
            break

        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"


def main():

    print("="*40)
    print("      TIC TAC TOE GAME")
    print("="*40)

    while True:

        play_game()

        again = input("Play Again? (Y/N): ").upper()

        if again != "Y":
            print("Thank you for playing!")
            break


if __name__ == "__main__":
    main()