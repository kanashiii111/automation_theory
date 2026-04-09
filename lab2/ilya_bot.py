ROCK = 1
PAPER = 2
SCISSORS = 3
WIN = 1
DRAW = 0
LOSE = -1


my_move = 0 # МХ
history = [] # Ист

def set_parameters(set_count: int, wins_per_set: int) -> None: ...
def on_game_start() -> None: ...
def on_game_end() -> None: ...

def counter(choice: int) -> int: # Контр-ход (Таблица №3)
    if choice == ROCK: return PAPER
    if choice == PAPER: return SCISSORS
    return ROCK

def get_result(my_move: int, opp_move: int): # Определение Рез
    if my_move == opp_move:
        return DRAW
    if [0, 2, 3, 1][opp_move] == my_move:
        return LOSE
    return WIN

def update_history(my_move, opp_move, result: int): # Обновление истории
    history.append((my_move, opp_move, result))
    
def find_pattern(): # Поиск паттерна в Ист
    if len(history) < 4:
        return -1
    pattern = tuple()
    for i in range(-3, 0):
        pattern += (history[i][1], history[i][2])
    
    for i in range(len(history) - 4):
        current_pattern = tuple()
        for j in range(3):
            current_pattern += (history[i + j][1], history[i + j][2])
        if current_pattern == pattern:
            return i
    return -1 

def get_next_opp_move(pattern): # Определение СХС
    next_opp_move = history[pattern + 3][1]
    return next_opp_move

def get_next_my_move(next_opp_move): # Определение СМХ
    return counter(next_opp_move)

def choose(previous_opponent_choice: int) -> int: # Получить ответ от сервера
    global my_move, round_count
    opp_move = previous_opponent_choice
    if opp_move == 0: # Первый ход?
        move = PAPER # Ход = Б
    else:
        result = get_result(my_move, opp_move) # Определение Рез
        update_history(my_move, opp_move, result) # Обновление Ист
        pattern = find_pattern() # Поиск паттерна в Ист
        if pattern != -1: # Паттерн найден?
            next_opp_move = get_next_opp_move(pattern) # Определение СХС
            next_my_move = get_next_my_move(next_opp_move) # Определение СМХ
            move = next_my_move # Ход = СМХ
        else:
            move = PAPER # Ход = Б

    my_move = move # МХ = Ход
    return move # Вернуть ход на сервер