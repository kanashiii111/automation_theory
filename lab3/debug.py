import random
import os
from typing import List, Tuple
from shizzr import (
    on_set_start,
    shoot,
    shot_result,
    is_cell_available,
    get_best_shot,
    hunt_damaged_1,
    hunt_damaged_2,
    update_map,
    game_state,
    SHOT_RESULT_EMPTY,
    SHOT_RESULT_DAMAGE,
    SHOT_RESULT_KILL,
    last_shot,
    round_count,
    strategies,
)

accs = []
shots_per_game = []

# Константы для тестирования (используем константы из бота)
TEST_SHOT_RESULT_EMPTY = SHOT_RESULT_EMPTY
TEST_SHOT_RESULT_DAMAGE = SHOT_RESULT_DAMAGE
TEST_SHOT_RESULT_KILL = SHOT_RESULT_KILL

class TestGameEngine:
    """Тестовый движок для проверки логики бота"""
    
    def __init__(self):
        self.bot_map = [
            [1, 0, 1, 0, 1, 0, 1, 0, 0, 0],
            [0, 0, 1, 0, 1, 0, 1, 0, 0, 0],
            [1, 0, 0, 0, 1, 0, 1, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
            [1, 0, 1, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 0, 1, 0, 0, 0, 0, 0],
            [1, 0, 0, 0, 1, 0, 0, 0, 0, 0],
            [0, 0, 1, 0, 1, 0, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        ]
        
        # Создаем тестовую карту противника со случайными кораблями
        self.opponent_map = [[0 for _ in range(10)] for _ in range(10)]
        self.place_test_ships()
        
        self.shots_history = []
        self.hit_cells = set()
        self.sunk_ships = []
        

    def place_test_ships(self):
        """Размещаем тестовые корабли на карте противника без касания"""
        # Очищаем карту
        self.opponent_map = [[0 for _ in range(10)] for _ in range(10)]
        
        # Список кораблей для размещения (размер: количество)
        ships_to_place = [
            (4, 1),  # 1 четырехпалубный
            (3, 2),  # 2 трехпалубных
            (2, 3),  # 3 двухпалубных
            (1, 4)   # 4 однопалубных
        ]
        
        placed_ships = []
        
        for ship_size, count in ships_to_place:
            for _ in range(count):
                placed = False
                attempts = 0
                
                while not placed and attempts < 100:  # Ограничим попытки
                    # Случайная ориентация
                    horizontal = random.choice([True, False])
                    
                    if horizontal:
                        # Горизонтальный корабль
                        max_col = 10 - ship_size
                        r = random.randint(0, 9)
                        c = random.randint(0, max_col)
                        
                        # Проверяем, можно ли разместить корабль
                        can_place = True
                        
                        # Проверяем клетки корабля и вокруг них
                        for i in range(-1, ship_size + 1):
                            for j in range(-1, 2):
                                check_r = r + j
                                check_c = c + i
                                
                                if 0 <= check_r < 10 and 0 <= check_c < 10:
                                    if self.opponent_map[check_r][check_c] == 1:
                                        can_place = False
                                        break
                        
                        if can_place:
                            # Размещаем корабль
                            ship_cells = []
                            for i in range(ship_size):
                                self.opponent_map[r][c + i] = 1
                                ship_cells.append((r, c + i))
                            
                            placed_ships.append(ship_cells)
                            placed = True
                    
                    else:
                        # Вертикальный корабль
                        max_row = 10 - ship_size
                        r = random.randint(0, max_row)
                        c = random.randint(0, 9)
                        
                        # Проверяем, можно ли разместить корабль
                        can_place = True
                        
                        # Проверяем клетки корабля и вокруг них
                        for i in range(-1, ship_size + 1):
                            for j in range(-1, 2):
                                check_r = r + i
                                check_c = c + j
                                
                                if 0 <= check_r < 10 and 0 <= check_c < 10:
                                    if self.opponent_map[check_r][check_c] == 1:
                                        can_place = False
                                        break
                        
                        if can_place:
                            # Размещаем корабль
                            ship_cells = []
                            for i in range(ship_size):
                                self.opponent_map[r + i][c] = 1
                                ship_cells.append((r + i, c))
                            
                            placed_ships.append(ship_cells)
                            placed = True
                    
                    attempts += 1
                
                if not placed:
                    print(f"Предупреждение: не удалось разместить корабль размером {ship_size}")
    
        # Альтернативная фиксированная расстановка (для отладки)
        if not placed_ships:
            print("Используем фиксированную расстановку")
            fixed_ships = [
                # 4-палубный
                [(0, 0), (0, 1), (0, 2), (0, 3)],
                # 3-палубные
                [(2, 5), (3, 5), (4, 5)],
                [(6, 7), (7, 7), (8, 7)],
                # 2-палубные
                [(2, 0), (3, 0)],
                [(5, 2), (5, 3)],
                [(8, 4), (8, 5)],
                # 1-палубные
                [(0, 9)],
                [(3, 8)],
                [(7, 0)],
                [(9, 5)]
            ]
            
            # Очищаем карту снова
            self.opponent_map = [[0 for _ in range(10)] for _ in range(10)]
            
            for ship in fixed_ships:
                for cell in ship:
                    r, c = cell
                    self.opponent_map[r][c] = 1
                    # Проверяем, что вокруг нет других кораблей
                    for dr in [-1, 0, 1]:
                        for dc in [-1, 0, 1]:
                            if dr == 0 and dc == 0:
                                continue
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < 10 and 0 <= nc < 10:
                                if self.opponent_map[nr][nc] == 1:
                                    print(f"ОШИБКА: Корабли касаются в клетках {cell} и ({nr}, {nc})")
        
        print("Корабли размещены. Всего кораблей:", len(placed_ships))
        
        # Отладочный вывод расстановки
        print("\nРасстановка кораблей противника:")
        print("   " + " ".join(str(i) for i in range(10)))
        for i in range(10):
            row_display = []
            for j in range(10):
                if self.opponent_map[i][j] == 1:
                    row_display.append("■")
                else:
                    row_display.append("·")
            print(f"{i:2} " + " ".join(row_display))
        print()

    def validate_ship_placement(self):
        """Проверяет корректность расстановки кораблей"""
        occupied_cells = []
        for i in range(10):
            for j in range(10):
                if self.opponent_map[i][j] == 1:
                    occupied_cells.append((i, j))
        
        if len(occupied_cells) != 20:
            print(f"ОШИБКА: Неправильное количество занятых клеток: {len(occupied_cells)} вместо 20")
            return False
        
        # Проверяем расстояния между кораблями
        for i, (r1, c1) in enumerate(occupied_cells):
            for j, (r2, c2) in enumerate(occupied_cells[i+1:], i+1):
                # Проверяем, находятся ли клетки рядом (через угол тоже нельзя)
                if abs(r1 - r2) <= 1 and abs(c1 - c2) <= 1:
                    print(f"ОШИБКА: Корабли касаются в клетках ({r1},{c1}) и ({r2},{c2})")
                    return False
        
        return True
    
    def process_shot(self, shot: Tuple[int, int]) -> int:
        """Обрабатывает выстрел и возвращает результат"""
        r, c = shot
        self.shots_history.append(shot)
        
        if not (0 <= r < 10 and 0 <= c < 10):
            return TEST_SHOT_RESULT_EMPTY
            
        if self.opponent_map[r][c] == 0:
            return TEST_SHOT_RESULT_EMPTY
            
        # Проверяем, является ли этот выстрел частью корабля
        self.hit_cells.add(shot)
        
        # Находим все клетки корабля
        ship_cells = self.find_ship_cells(shot)
        
        # Проверяем, все ли клетки корабля подбиты
        if all(cell in self.hit_cells for cell in ship_cells):
            self.sunk_ships.append(ship_cells)
            return TEST_SHOT_RESULT_KILL
            
        return TEST_SHOT_RESULT_DAMAGE
    
    def find_ship_cells(self, start_cell: Tuple[int, int]) -> List[Tuple[int, int]]:
        """Находит все клетки корабля, начиная с заданной клетки"""
        r, c = start_cell
        ship_cells = [start_cell]
        visited = set([start_cell])
        
        # Поиск в глубину по горизонтали и вертикали
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            while 0 <= nr < 10 and 0 <= nc < 10:
                if self.opponent_map[nr][nc] == 1 and (nr, nc) not in visited:
                    ship_cells.append((nr, nc))
                    visited.add((nr, nc))
                else:
                    break
                nr, nc = nr + dr, nc + dc
        
        # Убираем дубликаты
        unique_cells = []
        for cell in ship_cells:
            if cell not in unique_cells:
                unique_cells.append(cell)
        
        return unique_cells
    
    def display_maps(self):
        """Отображает карты для отладки"""
        print("\n" + "="*60)
        print("КАРТА ПРОТИВНИКА (скрытая):")
        print("   " + " ".join(str(i) for i in range(10)))
        for i in range(10):
            row_display = []
            for j in range(10):
                if (i, j) in self.hit_cells:
                    if any((i, j) in ship for ship in self.sunk_ships):
                        row_display.append("X")  # Убитый корабль
                    else:
                        row_display.append("●")  # Раненый корабль
                elif (i, j) in [shot for shot in self.shots_history]:
                    row_display.append("○")  # Промах
                else:
                    row_display.append("·")  # Не стреляли
            print(f"{i:2} " + " ".join(row_display))
        
        print("\nИНФОРМАЦИЯ О ИГРЕ:")
        print(f"Всего выстрелов: {len(self.shots_history)}")
        print(f"Попаданий: {len(self.hit_cells)}")
        print(f"Убито кораблей: {len(self.sunk_ships)}")
        print("="*60 + "\n")

def test_bot_logic():
    """Основная функция тестирования логики бота"""
    print("НАЧАЛО ТЕСТИРОВАНИЯ БОТА")
    print("="*60)
    
    # Инициализируем тестовый движок
    test_engine = TestGameEngine()
    
    # Инициализируем состояние игры бота (важно вызвать это здесь!)
    on_set_start()
    
    # Сбрасываем глобальные переменные
    global last_shot, round_count
    last_shot = (0, 0)
    round_count = 0
    
    # Тестируем несколько ходов
    max_shots = 100  # Увеличим количество выстрелов
    shots_made = 0
    
    while shots_made < max_shots:
        # Бот делает выстрел
        shot = shoot()
        
        # Проверяем валидность выстрела
        if not isinstance(shot, tuple) or len(shot) != 2:
            print(f"ОШИБКА: Неверный формат выстрела: {shot}")
            break
        
        r, c = shot
        if not (0 <= r < 10 and 0 <= c < 10):
            print(f"ОШИБКА: Выстрел за пределами поля: {shot}")
            break
        
        # Обрабатываем выстрел в тестовом движке
        result = test_engine.process_shot(shot)
        
        # Передаем результат боту
        shot_result(result)
        
        # Отображаем информацию о ходе
        result_text = {
            TEST_SHOT_RESULT_EMPTY: "ПРОМАХ",
            TEST_SHOT_RESULT_DAMAGE: "РАНЕН",
            TEST_SHOT_RESULT_KILL: "УБИТ"
        }
        
        print(f"Ход {shots_made + 1}: Выстрел в {shot} -> {result_text[result]}")
        
        # Отображаем карты каждые 20 ходов
        if (shots_made + 1) % 20 == 0:
            test_engine.display_maps()
        
        # Проверяем, не закончилась ли игра
        if len(test_engine.sunk_ships) == 10:
            print("\n" + "="*60)
            print("ВСЕ КОРАБЛИ ПРОТИВНИКА УНИЧТОЖЕНЫ!")
            print("="*60)
            break
        
        shots_made += 1
    
    # Финальный вывод
    test_engine.display_maps()
    print("\n" + "="*60)
    print("ТЕСТИРОВАНИЕ ЗАВЕРШЕНО")
    print(f"Итоговые показатели:")
    print(f"- Всего выстрелов: {shots_made}")
    print(f"- Попаданий: {len(test_engine.hit_cells)}")
    
    accuracy = (len(test_engine.hit_cells)/shots_made*100 if shots_made > 0 else 0)
    print(f"- Точность: {accuracy:.1f}%")
    accs.append(accuracy)
    shots_per_game.append(shots_made)
    
    print(f"- Убито кораблей: {len(test_engine.sunk_ships)}/10")
    print("="*60)
    
    return len(test_engine.sunk_ships) == 10, shots_made

def unit_tests():
    """Юнит-тесты для отдельных функций бота"""
    print("\n" + "="*60)
    print("ЮНИТ-ТЕСТЫ")
    print("="*60)
    
    # Тест 1: Проверка функции is_cell_available
    print("\nТест 1: Проверка is_cell_available")
    on_set_start()  # Сбрасываем состояние
    
    # Должна быть доступна, так как карта заполнена 2
    test_cell = (0, 0)
    print(f"Клетка {test_cell} доступна: {is_cell_available(test_cell)}")
    
    # Помечаем клетку как промах
    game_state["opp_map"][0][0] = 0
    print(f"Клетка {test_cell} после пометки доступна: {is_cell_available(test_cell)}")
    
    
    # Тест 3: Проверка стратегий
    print("\nТест 3: Проверка стратегий")
    on_set_start()
    print(f"Стратегия 4: {len(strategies['strategy_4'])} клеток")
    print(f"Стратегия 3: {len(strategies['strategy_3'])} клеток") 
    print(f"Стратегия 2: {len(strategies['stragety_2'])} клеток")
    
    print("="*60)

def debug_game_state():
    """Функция для отладки состояния игры"""
    print("\n" + "="*60)
    print("ОТЛАДКА СОСТОЯНИЯ ИГРЫ")
    print("="*60)
    
    print(f"Текущая стратегия: {'4' if game_state['strategy'] == strategies['strategy_4'] else '3' if game_state['strategy'] == strategies['strategy_3'] else '2'}")
    print(f"Количество ранений текущего корабля: {game_state['ship_damaged_cells_count']}")
    print(f"Первый выстрел по кораблю: {game_state['ship_first_damaged']}")
    print(f"Последний выстрел по кораблю: {game_state['ship_last_damaged']}")
    print(f"Ориентация корабля: {game_state['ship_orientation']}")
    print(f"Направление стрельбы: {game_state['shot_direction']}")
    
    print("\nЖивые корабли противника:")
    for ship_type, count in game_state["alive_ships"].items():
        print(f"  {ship_type}: {count}")
    
    # Подсчитываем доступные клетки на карте
    available_cells = 0
    for i in range(10):
        for j in range(10):
            if is_cell_available((i, j)):
                available_cells += 1
    
    print(f"\nДоступных клеток на карте: {available_cells}")
    
    print("="*60)

# Исправление функций в боте (если они не определены)
import sys
import types

# Проверяем и добавляем недостающие функции в модуль бота

# Основная функция запуска тестов
if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    num_tests = 10  # Можно изменить на большее количество тестов
    victories = 0
    total_shots = 0
    
    print(f"ЗАПУСК СЕРИИ ИЗ {num_tests} ТЕСТОВ БОТА МОРСКОГО БОЯ")
    print("="*60)
    
    for i in range(num_tests):
        on_set_start()
        print(f"\nТЕСТ #{i+1}")
        print("-"*40)
        
        # Запускаем тест
        game_won, shots_used = test_bot_logic()
        
        if game_won:
            victories += 1
            total_shots += shots_used
        
        print(f"\nРезультат теста #{i+1}: {'ПОБЕДА' if game_won else 'ПРОИГРЫШ'}")
        print(f"Выстрелов использовано: {shots_used}")
    
    # Итоговая статистика
    print("\n" + "="*60)
    print("ИТОГОВАЯ СТАТИСТИКА")
    print("="*60)
    
    if accs:
        print(f"Всего тестов: {num_tests}")
        print(f"Побед: {victories}")
        print(f"Процент побед: {(victories/num_tests)*100:.1f}%")
        
        if victories > 0:
            print(f"Среднее количество выстрелов на победу: {total_shots/victories:.1f}")
        
        if len(accs) > 0:
            print(f"Средняя точность: {sum(accs)/len(accs):.1f}%")
            print(f"Лучшая точность: {max(accs):.1f}%" if len(accs) > 0 else "Нет данных")
            print(f"Худшая точность: {min(accs):.1f}%" if len(accs) > 0 else "Нет данных")
    else:
        print("Нет данных для статистики")
    
    print("="*60)