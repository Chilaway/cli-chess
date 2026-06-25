class Board:
    def __init__(self):
        self.grid = [["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"],["♙"]*8,[["" for i in range(8)] for j in range(4)], ["♟"]*8, ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"]]

    def is_square_empty(self, row, column):
        if (0 <= row < 8 and 0 <= column < 8) and (type(row) == int and type(column) == int):
            if self.grid[row][column] == "":
                return True
            return False
        else:
            raise Exception("Invalid position")

    def occupied_by(self, row, column, colour):
        if colour.lower().strip() == "white" and (0 <= row < 8 and 0 <= column < 8) and (type(row) == int and type(column) == int):
            if self.grid[row][column] in ["♜", "♞", "♝", "♛", "♚", "♟"]:
                return True
            return False
        elif colour.lower.strip() == "black" and (0 <= row < 8 and 0 <= column < 8) and (type(row) == int and type(column) == int):
            if self.grid[row][column] in ["♖", "♘", "♗", "♕", "♔", "♙"]:
                return True
            return False
        elif (0 <= row < 8 and 0 <= column < 8) and (type(row) == int and type(column) == int):
            return False
        raise Exception("Invalid position")

    def get_piece(self, row, column) -> str:
        return self.grid[row][column]

    def move(self, start_row, start_column, end_row, end_column):
        self.grid[end_row][end_column] = self.grid[start_row][start_column]
        self.grid[start_row][start_column] = ""

    def is_checked(self, w_king_row, w_king_column, b_king_row, b_king_column, colour):
        if colour.lower().strip() == "black":
            for row in self.grid:
                pass

print("a")
print("\033[H\033[2J", end="")
print("b")