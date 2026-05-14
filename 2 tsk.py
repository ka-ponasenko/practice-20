class NavalBattle:
    playing_field = [[0]*10 for i in range(10)]
    _hits = [['' for i in range(10)] for i in range(10)]
    
    def __init__(self, symbol):
        """Инициализация игрока - задается символ для отметки попаданий"""
        self.symbol = symbol
    
    @staticmethod
    def show():
        """Статический метод: выводит игровое поле"""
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
    
    def shot(self, x, y):
        """
        Метод выстрела
        x, y - координаты (от 1 до 10, отсчет с верхнего левого угла)
        """

        i = x - 1
        j = y - 1
        
        if not (0 <= i < 10 and 0 <= j < 10):
            print("Неверные координаты!")
            return
        
        if NavalBattle._hits[i][j]:
            print("Уже стреляли сюда!")
            return
        
        if NavalBattle.playing_field[i][j] == 1:
            NavalBattle._hits[i][j] = self.symbol
            print("попал")
        else:
            NavalBattle._hits[i][j] = 'o'
            print("мимо")
    
    def show_field(self):
        """Метод экземпляра: показывает поле с точки зрения текущего игрока"""
        print(f"\nПоле игрока {self.symbol}:")
        NavalBattle.show()


def main():
    NavalBattle.playing_field = [
        [0, 1, 1, 1, 0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 1, 0, 0, 1, 0],
        [1, 1, 1, 0, 0, 1, 0, 0, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 1, 0, 0, 1, 0, 0]
    ]
    
    player1 = NavalBattle('#')
    player2 = NavalBattle('*')
    
    print("Начальное поле:")
    NavalBattle.show()
    print("\n" + "="*50 + "\n")
    
    print("--- Ход player1 ---")
    player1.shot(6, 2)
    player1.shot(6, 1)
    print("\n" + "="*50 + "\n")
    
    print("--- Ход player2 ---")
    player2.shot(1, 2)
    player2.shot(6, 4)
    player2.shot(6, 5)
    player2.shot(3, 3)
    print("\n" + "="*50 + "\n")
    
    player2.show_field()
    print("\n" + "="*50 + "\n")
    
    print("--- Ход player1 ---")
    player1.shot(1, 1)
    print("\n" + "="*50 + "\n")
    
    print("Финальное поле:")
    NavalBattle.show()


if __name__ == "__main__":
    main()