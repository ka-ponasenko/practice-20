import random

class NavalBattle:
    playing_field = None
    _hits = None
    
    def __init__(self, symbol) -> None:
        """Initialize player - sets a symbol for marking hits"""
        self.symbol = symbol
    
    @classmethod
    def new_game(cls) -> None:
        """
        Creates game board and randomly places ships.
        
        Ship quantities:
        - 1 four-deck ship (size 4)
        - 2 three-deck ships (size 3)
        - 3 double-deck ships (size 2)
        - 4 single-deck ships (size 1)
        
        Ships cannot touch each other (including diagonally).
        """
        cls.playing_field = [[0 for i in range(10)] for i in range(10)]
        cls._hits = [['' for i in range(10)] for i in range(10)]
        
        ships = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]
        
        for size in ships:
            placed = False
            while not placed:
                row = random.randint(0, 9)
                col = random.randint(0, 9)
                direction = random.choice(['horizontal', 'vertical'])
                
                if direction == 'horizontal' and col + size > 10:
                    continue
                if direction == 'vertical' and row + size > 10:
                    continue
                
                free = True
                for i in range(size):
                    if direction == 'horizontal':
                        r, c = row, col + i
                    else:
                        r, c = row + i, col
                    
                    if cls.playing_field[r][c] == 1:
                        free = False
                        break
                    
                    for dr in [-1, 0, 1]:
                        for dc in [-1, 0, 1]:
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < 10 and 0 <= nc < 10:
                                if cls.playing_field[nr][nc] == 1:
                                    free = False
                                    break
                        if not free:
                            break
                
                if free:
                    for i in range(size):
                        if direction == 'horizontal':
                            cls.playing_field[row][col + i] = 1
                        else:
                            cls.playing_field[row + i][col] = 1
                    placed = True
    
    @staticmethod
    def show() -> None:
        """
        Displays the game board with current hit markers.
        
        Symbols:
        - '~' : unknown cell (no shot yet)
        - 'o' : miss (shot hit empty water)
        - '#' or '*' : hit (ship destroyed cell)
        """
        if NavalBattle.playing_field is None:
            print("игровое поле не заполнено")
            return
        
        print("   " + " ".join(f"{i+1:2}" for i in range(10)))
        print("   " + "-" * 31)
        
        for i in range(10):
            row_display = f"{i+1:2} |"
            
            for j in range(10):
                hit_symbol = NavalBattle._hits[i][j]
                
                if hit_symbol:
                    if hit_symbol == 'o':
                        row_display += f" {hit_symbol} "
                    else:
                        row_display += f" {hit_symbol} "
                else:
                    row_display += " ~ "
            
            print(row_display + "|")
        print("   " + "-" * 31)
    
    def shot(self, x, y) -> None:
        """
        Perform a shot at the specified coordinates.
        
        Args:
            x: X coordinate (1 to 10, counting from top-left corner)
            y: Y coordinate (1 to 10, counting from top-left corner)
        
        Possible outputs:
        - "игровое поле не заполнено" : if new_game() wasn't called
        - "Неверные координаты!" : if x or y are outside 1-10 range
        - "ошибка" : if the cell was already shot at
        - "попал" : if a ship was hit
        - "мимо" : if the shot hit empty water
        """
        if NavalBattle.playing_field is None:
            print("игровое поле не заполнено")
            return
        
        i = x - 1
        j = y - 1
        
        if not (0 <= i < 10 and 0 <= j < 10):
            print("Неверные координаты!")
            return
        
        if NavalBattle._hits[i][j]:
            print("ошибка")
            return
        
        if NavalBattle.playing_field[i][j] == 1:
            NavalBattle._hits[i][j] = self.symbol
            print("попал")
        else:
            NavalBattle._hits[i][j] = 'o'
            print("мимо")
    
    def show_field(self) -> None:
        """
        Shows the board from the current player's perspective.
        Displays player's symbol as a header before the board.
        """
        print(f"\nPlayer {self.symbol}'s board:")
        NavalBattle.show()


def main() -> None:
    """
    Main function to demonstrate the game.
    
    Steps:
    1. Create a new game board with random ship placement
    2. Create two players with symbols '#' and '*'
    3. Show initial empty board
    4. Demonstrate player1 shots (including duplicate shot error)
    5. Demonstrate player2 shots
    6. Show player2's board
    7. Show final board after all shots
    """
    NavalBattle.new_game()
    
    player1 = NavalBattle('#')
    player2 = NavalBattle('*')
    
    print("Initial board:")
    NavalBattle.show()
    print("\n" + "="*50 + "\n")
    
    print("--- Player 1's turn ---")
    player1.shot(6, 2)
    player1.shot(6, 2)  
    print("\n" + "="*50 + "\n")
    
    print("--- Player 2's turn ---")
    player2.shot(1, 2)
    player2.shot(6, 4)
    player2.shot(6, 5)
    player2.shot(3, 3)
    print("\n" + "="*50 + "\n")
    
    player2.show_field()
    print("\n" + "="*50 + "\n")
    
    print("--- Player 1's turn ---")
    player1.shot(1, 1)
    print("\n" + "="*50 + "\n")
    
    print("Final board:")
    NavalBattle.show()


if __name__ == "__main__":
    main()