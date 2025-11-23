import random
import os

class GameStatistics:
    def __init__(self):
        self.papk_statist = "game_stats"
        os.makedirs(self.papk_statist, exist_ok=True)
        self.file_statist = os.path.join(self.papk_statist, "game_results.txt")
    
    def save_result(self, winner, razmer_pol):
        try:
            with open(self.file_statist, 'a', encoding='utf-8') as f:
                f.write(f"Доска: {razmer_pol}x{razmer_pol} | Победитель: {winner}\n")
            print(f"Результат сохранен в {self.file_statist}")
        except Exception as e:
            print(f"Ошибка сохранения статистики: {e}")

class TicTacToe:
    def __init__(self):
        self.doska_klet = []
        self.player = ''
        self.size = 0
        self.nach_game = True
        self.result = GameStatistics()
    
    def get_valid_size(self):
        while True:
            try:
                razmer_pol = int(input("Введите размер доски (3-9): "))
                if 3 <= razmer_pol <= 9:
                    return razmer_pol
                else:
                    print("Ошибка, размер должен быть от 3 до 9")
            except ValueError:
                print("Пожалуйста, введите число")
    
    def create_board(self, size):
        doska_klet = []
        for i in range(size):
            strok = ['.' for _ in range(size)]
            doska_klet.append(strok)
        return doska_klet
    
    def print_board(self):
        print("\n   ", end="")
        for stolb in range(self.size):
            print(f"{stolb+1} ", end="")
        print()
        
        for strok in range(self.size):
            print(f"{strok+1}  ", end="")
            for stolb in range(self.size):
                print(f"{self.doska_klet[strok][stolb]} ", end="")
            print()
    
    def get_player_move(self):
        while True:
            try:
                hod = input(f"Игрок {self.player}, введите строку и столбец (например: 1 2): ")
                strok_strok, stolb_strok = hod.split()
                strok = int(strok_strok) - 1
                stolb = int(stolb_strok) - 1
                
                if 0 <= strok < self.size and 0 <= stolb < self.size:
                    if self.doska_klet[strok][stolb] == '.':
                        self.doska_klet[strok][stolb] = self.player
                        return
                    else:
                        print("Эта клетка уже занята")
                else:
                    print(f"Неверные координаты, используйте числа от 1 до {self.size}")
            except (ValueError, IndexError):
                print("Введите два числа через пробел (например: 1 2)")
    
    def check_win(self, playyy):
        for strok in range(self.size):
            if all(self.doska_klet[strok][stolb] == playyy for stolb in range(self.size)):
                return True
        
        for stolb in range(self.size):
            if all(self.doska_klet[strok][stolb] == playyy for strok in range(self.size)):
                return True
        
        if all(self.doska_klet[i][i] == playyy for i in range(self.size)):
            return True
        if all(self.doska_klet[i][self.size-1-i] == playyy for i in range(self.size)):
            return True
        
        return False
    
    def is_board_full(self):
        for strok in self.doska_klet:
            if '.' in strok:
                return False
        return True
    
    def switch_player(self):
        self.player = 'O' if self.player == 'X' else 'X'
    
    def play_game(self):
        self.player = random.choice(['X', 'O'])
        print(f"Первым ходит игрок {self.player}!")
        
        while self.nach_game:
            self.print_board()
            self.get_player_move()
            
            if self.check_win(self.player):
                self.print_board()
                print(f"Игрок {self.player} победил")
                self.result.save_result(self.player, self.size)
                self.nach_game = False
            elif self.is_board_full():
                self.print_board()
                print("Ничья")
                self.result.save_result('Ничья', self.size)
                self.nach_game = False
            else:
                self.switch_player()

def main():
    print("Крестики-нолики")
    
    while True:
        igra = TicTacToe()
        
        igra.size = igra.get_valid_size()
        igra.doska_klet = igra.create_board(igra.size)
        
        igra.play_game()
        
        while True:
            play_again = input("\nХотите сыграть еще раз? (да/нет): ").lower()
            if play_again in ['да', 'нет']:
                break
            print("Пожалуйста, введите 'да' или 'нет'")
        
        if play_again == 'нет':
            print("Спасибо за игру...Выход из игры)")
            break

if __name__ == "__main__":
    main()