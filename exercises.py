class Game:
    def __init__(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }

    def print_board(self):
        b = self.board
        print(f"""
            A   B   C
        1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
            ----------
        2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
            ----------
        3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)

    def print_message(self):
        if self.tie:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} is the winner")
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        self.print_board()
        self.print_message()

    def get_move(self):
        while True:
            move = input("Enter a valid move (example: A1): ").lower()
            if move not in self.board:
                print("Invalid input")
                continue
            if self.board[move] is not None:
                print("lol, Try again.")
                continue
            self.board[move] = self.turn
            break

    def check_for_winner(self):
        b = self.board
        # row
        if b['a1'] and (b['a1'] == b['b1'] == b['c1']):
            self.winner = self.turn
        elif b['a2'] and (b['a2'] == b['b2'] == b['c2']):
            self.winner = self.turn
        elif b['a3'] and (b['a3'] == b['b3'] == b['c3']):
            self.winner = self.turn
        # column
        elif b['a1'] and (b['a1'] == b['a2'] == b['a3']):
            self.winner = self.turn
        elif b['b1'] and (b['b1'] == b['b2'] == b['b3']):
            self.winner = self.turn
        elif b['c1'] and (b['c1'] == b['c2'] == b['c3']):
            self.winner = self.turn
        # diagonal
        elif b['a1'] and (b['a1'] == b['b2'] == b['c3']):
            self.winner = self.turn
        elif b['a3'] and (b['a3'] == b['b2'] == b['c1']):
            self.winner = self.turn

    def check_for_tie(self):
        if all(value is not None for value in self.board.values()) and self.winner is None:
            self.tie = True

    def switch_turn(self):
        self.turn = 'O' if self.turn == 'X' else 'X'

    def play_game(self):
        print("welcome to tic-tac-toe, let's play")
        while not self.winner and not self.tie:
            self.render()
            self.get_move()
            self.check_for_winner()
            self.check_for_tie()
            if not self.winner and not self.tie:
                self.switch_turn()
        # Final render to show game outcome
        self.render()


# -----------------------------
# Run the game
# -----------------------------
game_instance = Game()
game_instance.play_game()
