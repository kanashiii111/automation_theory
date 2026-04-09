SHOT_RESULT_EMPTY: int = 0  # Промах
SHOT_RESULT_DAMAGE: int = 2  # Корабль соперника ранен (подбит)
SHOT_RESULT_KILL: int = 3  # Корабль соперника убит (подбиты все палубы)

last_shot = (0, 0) # МХ
round_count = 0 # НР
set_count = 0

strategies = {
    "strategy_4": [ # М4
        (0, 0), (4, 0), (3, 1), (2, 2), (1, 3), (0, 4),
        (8, 0), (7, 1), (6, 2), (5, 3), (4, 4), (3, 5), (2, 6), (1, 7), (0, 8),
        (9, 3), (8, 4), (7, 5), (6, 6), (5, 7), (4, 8), (3, 9), 
        (9, 7), (8, 8), (7, 9)
    ],
    "strategy_3": [ # М3
        (2, 0), (1, 1), (0, 2),
        (6, 0), (5, 1), (4, 2), (3, 3), (2, 4), (1, 5), (0, 6),
        (9, 1), (8, 2), (7, 3), (6, 4), (5, 5), (4, 6), (3, 7), (2, 8), (1, 9),
        (9, 5), (8, 6), (7, 7), (6, 8), (5, 9),
        (9, 9)
    ],
    "strategy_2": [ # М2
        (1, 0), (0, 1),
        (3, 0), (2, 1), (1, 2), (0, 3),
        (5, 0), (4, 1), (3, 2), (2, 3), (1, 4), (0, 5),
        (7, 0), (6, 1), (5, 2), (4, 3), (3, 4), (2, 5), (1, 6), (0, 7),
        (9, 0), (8, 1), (7, 2), (6, 3), (5, 4), (4, 5), (3, 6), (2, 7), (1, 8), (0, 9),
        (9, 2), (8, 3), (7, 4), (6, 5), (5, 6), (4, 7), (3, 8), (2, 9),
        (9, 4), (8, 5), (7, 6), (6, 7), (5, 8), (4, 9),
        (9, 6), (8, 7), (7, 8), (6, 9),
        (9, 8), (8, 9)
    ]
}

game_state = {
    "opp_map": [], # Карта
    "last_shot_result": -1,
    "ship_damaged_cells": set(), # СРК
    "ship_damaged_cells_count": 0, # СР
    "ship_first_damaged": [], # НТ
    "ship_last_damaged": [], # ПРП
    "ship_orientation": "", # ОР
    "shot_direction": "", # НАПР
    "alive_ships": {"1deck": 4, "2deck": 3, "3deck": 2, "4deck": 1}, # СЖК
    "count4" : 0, # C4
    "count3" : 0, # C3
    "count2" : 0, # C2
}

def set_parameters(set_count: int) -> None: ... 
def on_game_start() -> None: ... 
def on_set_start() -> None:
    global game_state, round_count, last_shot
    round_count = 0
    last_shot = (0, 0)
    game_state["count4"] = 0
    game_state["count3"] = 0
    game_state["count2"] = 0
    strategies["strategy_4"] = [ # М4
        (0, 0), (4, 0), (3, 1), (2, 2), (1, 3), (0, 4),
        (8, 0), (7, 1), (6, 2), (5, 3), (4, 4), (3, 5), (2, 6), (1, 7), (0, 8),
        (9, 3), (8, 4), (7, 5), (6, 6), (5, 7), (4, 8), (3, 9), 
        (9, 7), (8, 8), (7, 9)
    ]
    strategies["strategy_3"] = [
        (2, 0), (1, 1), (0, 2),
        (6, 0), (5, 1), (4, 2), (3, 3), (2, 4), (1, 5), (0, 6),
        (9, 1), (8, 2), (7, 3), (6, 4), (5, 5), (4, 6), (3, 7), (2, 8), (1, 9),
        (9, 5), (8, 6), (7, 7), (6, 8), (5, 9),
        (9, 9)
    ]
    strategies["strategy_2"] = [
        (1, 0), (0, 1),
        (3, 0), (2, 1), (1, 2), (0, 3),
        (5, 0), (4, 1), (3, 2), (2, 3), (1, 4), (0, 5),
        (7, 0), (6, 1), (5, 2), (4, 3), (3, 4), (2, 5), (1, 6), (0, 7),
        (9, 0), (8, 1), (7, 2), (6, 3), (5, 4), (4, 5), (3, 6), (2, 7), (1, 8), (0, 9),
        (9, 2), (8, 3), (7, 4), (6, 5), (5, 6), (4, 7), (3, 8), (2, 9),
        (9, 4), (8, 5), (7, 6), (6, 7), (5, 8), (4, 9),
        (9, 6), (8, 7), (7, 8), (6, 9),
        (9, 8), (8, 9)
    ]
    game_state["alive_ships"] = {"1deck": 4, "2deck": 3, "3deck": 2, "4deck": 1}
    game_state["ship_damaged_cells_count"] = 0
    game_state["opp_map"] = [
        [2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
    ]
    game_state["ship_damaged_cells"] = set()
    game_state["ship_first_damaged"] = []
    game_state["ship_last_damaged"] = []
    game_state["ship_orientation"] = ""
    game_state["shot_direction"] = ""
    game_state["last_shot_result"] = -1

def get_map() -> list[list[int]]:
    maps = [
        # Map 1
        [
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [0, 0, 1, 0, 0, 0, 0, 0, 0, 1],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 0, 0, 0, 1, 1, 1, 0, 1],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 1, 1, 0, 0, 0, 1, 1, 1, 1]
        ],
        
        # Map 2
        [
            [1, 0, 1, 1, 1, 0, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 0, 1, 1, 0, 1, 1, 0, 1, 1],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
            [0, 0, 1, 0, 0, 0, 0, 0, 0, 0]
        ],
        
        # Map 3
        [
            [0, 0, 0, 0, 1, 0, 0, 1, 1, 1],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
            [0, 0, 1, 0, 0, 0, 0, 1, 0, 1],
            [0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
            [0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
            [0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
            [0, 1, 0, 0, 0, 0, 0, 1, 0, 1],
            [0, 0, 0, 0, 0, 0, 0, 1, 0, 1]
        ],
        
        # Map 4
        [
            [1, 1, 1, 0, 0, 0, 0, 0, 0, 1],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 0, 1, 0, 0, 1, 0, 0, 0, 0],
            [1, 0, 1, 0, 0, 0, 0, 0, 0, 0],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
            [1, 0, 1, 0, 0, 0, 0, 0, 0, 0],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 0, 1, 0, 1, 0, 0, 0, 0, 0],
            [1, 0, 1, 0, 0, 0, 0, 0, 1, 0]
        ],
        
        # Map 5
        [
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 1, 0, 0, 0, 1],
            [1, 0, 1, 0, 0, 0, 0, 0, 0, 0],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 0, 0, 1, 0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 1, 1, 0, 0, 0, 0, 1, 1, 1]
        ],
        
        # Map 6
        [
            [0, 0, 0, 0, 0, 0, 1, 1, 1, 1],
            [0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 1, 1, 0, 0, 1, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [0, 0, 1, 1, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
            [1, 1, 1, 0, 0, 1, 0, 0, 1, 1]
        ],
    ]
    return maps[set_count % len(maps)]

def is_cell_available(cell): # Проверка клетки на доступность (в схеме используется как Есть СВ/СП/СН/СЛ? / Промах)
    r, c = cell
    if not (0 <= r <= 9 and 0 <= c <= 9):
        return False
    mark = game_state["opp_map"][r][c]
    if mark == 0 or mark == 1:
        return False
    return True

def get_best_shot(): # Лучший Ход
    global strategies, game_state
    
    if (game_state["count4"] == 25):
        if (game_state["count3"] == 25):
            game_state["count2"] += 1
            cell = strategies["strategy_2"][0]
            best_move = cell
        else:
            game_state["count3"] += 1
            cell = strategies["strategy_3"][0]
            best_move = cell
    else:
        game_state["count4"] += 1
        cell = strategies["strategy_4"][0]
        best_move = cell
    return best_move
        
    
def hunt_damaged_1(): # Добивание 1
    dirs = [
        (-1, 0), # Сверху (Идет первым)
        (0, 1), # Справа (Идет вторым)
        (1, 0), # Снизу (Идет третьим)
        (0, -1) # Слева (Идет четвертым)
    ]
    for dir in dirs:
        # Сверху/Справа/Снизу/Слева
        next_cell = (game_state["ship_first_damaged"][0] + dir[0], game_state["ship_first_damaged"][1] + dir[1])
        # Есть СВ/СП/СН/СЛ?
        if is_cell_available(next_cell):
            # Определение НАПР
            game_state["shot_direction"] = "u" if dir == (-1, 0) else "r" if dir == (0, 1) else "d" if dir == (1, 0) else "l" 
            # Д1 = СВ/СП/СН/СЛ
            d1 = next_cell
            break
    # Вернуть Д1
    return d1

def hunt_damaged_2():
    start = game_state["ship_first_damaged"] # НТ
    end = game_state["ship_last_damaged"] # ПРП
    # ОР определена?
    if not (game_state["ship_orientation"] == "v" or game_state["ship_orientation"] == "h"):
        # Определение ОР
        if start[0] == end[0]:
            game_state["ship_orientation"] = "h"
        else:
            game_state["ship_orientation"] = "v"
    
    orientation = game_state["ship_orientation"]
    # ОР = Г?
    if orientation == "h":
        # НАПР = СП?
        if game_state["shot_direction"] == "r":
            # Справа
            right = (end[0], end[1] + 1)
            # Д2 = СП
            d2 = right
            # Есть СП?
            if is_cell_available(right) != True:
                # НАПР = СЛ
                game_state["shot_direction"] = "l"
                # Слева*
                left = (start[0], start[1] - 1)
                # Д2 = СЛ
                d2 = left
        else:
            # Слева
            left = (end[0], end[1] - 1)
            # Д2 = СЛ
            d2 = left
            # Есть СЛ?
            if is_cell_available(left) != True:
                # НАПР = СП
                game_state["shot_direction"] = "r"
                # Справа*
                right = (start[0], start[1] + 1)
                # Д2 = СП
                d2 = right
    else:
        # НАПР = СН?
        if game_state["shot_direction"] == "d":
            # Снизу
            down = (end[0] + 1, end[1])
            # Д2 = СН
            d2 = down
            # Есть СН?
            if is_cell_available(down) != True:
                # НАПР = СВ
                game_state["shot_direction"] = "u"
                # Сверху*
                up = (start[0] - 1, start[1])
                # Д2 = СВ
                d2 = up
        else:
            # Сверху*
            up = (end[0] - 1, end[1])
            # Д2 = СВ
            d2 = up
            # Есть СВ?
            if is_cell_available(up) != True:
                # НАПР = СН
                game_state["shot_direction"] = "d"
                # Снизу*
                down = (start[0] + 1, start[1])
                # Д2 = СН
                d2 = down
    # Вернуть Д2
    return d2

def mark_around(cells: list): # Вокруг
    for cell in cells:
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                around_cell = (cell[0] + dx, cell[1] + dy)
                if around_cell in strategies["strategy_2"]:
                    strategies["strategy_2"].remove(around_cell)
                    game_state["count2"] += 1
                if around_cell in strategies["strategy_3"]:
                    strategies["strategy_3"].remove(around_cell)
                    game_state["count3"] += 1
                if around_cell in strategies["strategy_4"]:
                    strategies["strategy_4"].remove(around_cell)
                    game_state["count4"] += 1
                if is_cell_available(around_cell):
                    r, c = around_cell
                    game_state["opp_map"][r][c] = 0

def update_map(): # Обновление карты
    result = game_state["last_shot_result"]
    r, c = last_shot
    if last_shot in strategies["strategy_2"]:
        strategies["strategy_2"].remove(last_shot)
        if game_state["count2"] != 50 - len(strategies["strategy_2"]):
            game_state["count2"] += 1
    if last_shot in strategies["strategy_3"]:
        strategies["strategy_3"].remove(last_shot)
        if game_state["count3"] != 25 - len(strategies["strategy_3"]):
            game_state["count3"] += 1
    if last_shot in strategies["strategy_4"]:
        strategies["strategy_4"].remove(last_shot)
        if game_state["count4"] != 25 - len(strategies["strategy_4"]):
            game_state["count4"] += 1
    
    if result == SHOT_RESULT_EMPTY:
        game_state["opp_map"][r][c] = 0
    elif result == SHOT_RESULT_DAMAGE:
        game_state["opp_map"][r][c] = 1
    elif result == SHOT_RESULT_KILL:
        game_state["opp_map"][r][c] = 1

def shoot() -> tuple[int, int]: # Главная СА
    global last_shot, round_count, game_state
    # Инкрементировать НР
    round_count += 1
    # Первый ход?
    if round_count == 1:
        # Лучший ход
        shot = get_best_shot()
    else:
        # Обновление карты
        update_map()
        # Промах?
        if game_state["last_shot_result"] == SHOT_RESULT_EMPTY:
            # Есть раненый?
            if game_state["ship_damaged_cells_count"] > 0:
                # СР > 1?
                if game_state["ship_damaged_cells_count"] > 1:
                    # Добивание 2
                    hunt2 = hunt_damaged_2()
                    shot = hunt2
                else:
                    # Добивание 1
                    hunt1 = hunt_damaged_1()
                    shot = hunt1
            else:
                # Лучший ход
                best_shot = get_best_shot()
                # Ход = ЛХ
                shot = best_shot
        # Ранили?
        elif game_state["last_shot_result"] == SHOT_RESULT_DAMAGE:
            # Инкрементируем СР
            game_state["ship_damaged_cells_count"] += 1
            # Обновление СРК 
            game_state["ship_damaged_cells"].add(last_shot)
            # ПРП = МХ
            game_state["ship_last_damaged"] = last_shot
            # СР > 1?
            if game_state["ship_damaged_cells_count"] > 1:
                # Добивание 2
                hunt2 = hunt_damaged_2()
                # Ход = Д2
                shot = hunt2
            else:
                # Определение НТ
                game_state["ship_first_damaged"] = last_shot
                # Добивание 1
                hunt1 = hunt_damaged_1()
                # Ход = Д1
                shot = hunt1
        else:
            # Инкрементируем СР
            game_state["ship_damaged_cells_count"] += 1
            # Обновление СРК 
            game_state["ship_damaged_cells"].add(last_shot)
            # ПРП = МХ
            game_state["ship_last_damaged"] = last_shot

            cells = list(game_state["ship_damaged_cells"])
            # Вокруг
            mark_around(cells)

            ship_size = game_state["ship_damaged_cells_count"]
            # Удаление корабля
            game_state["alive_ships"][f"{ship_size}deck"] -= 1
            # Очистка СРК
            game_state["ship_damaged_cells"] = set()

            # СР = 0
            game_state["ship_damaged_cells_count"] = 0

            game_state["ship_first_damaged"] = []
            game_state["ship_last_damaged"] = []
            game_state["ship_orientation"] = ""
            game_state["shot_direction"] = ""

            # Лучший ход
            best_shot  = get_best_shot()
            # Ход = ЛХ
            shot = best_shot
        
    last_shot = shot
    
    # Вернуть Ход на сервер
    return shot

def shot_result(result_code: int) -> None:
    game_state["last_shot_result"] = result_code # Получить ответ от сервера

def on_opponent_shot(cell: tuple[int, int]) -> None: ...
def on_set_end() -> None:
    global set_count
    set_count += 1
    
def on_game_end() -> None:
    global set_count
    set_count = 0