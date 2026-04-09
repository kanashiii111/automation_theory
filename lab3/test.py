set_count = 0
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
    
def is_valid_ship_placement(grid):
    """
    Check if ship placement follows Russian battleship rules.
    Returns (is_valid, error_message)
    """
    if len(grid) != 10 or any(len(row) != 10 for row in grid):
        return False, "Grid must be 10x10"
    
    # Track visited cells to identify ships
    visited = [[False] * 10 for _ in range(10)]
    ships = []
    
    def get_ship(r, c):
        """Get all cells of a ship starting from position (r, c)"""
        cells = [(r, c)]
        visited[r][c] = True
        
        # Check all 4 directions
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < 10 and 0 <= nc < 10 and grid[nr][nc] == 1 and not visited[nr][nc]:
                # Recursively get rest of ship
                ship_cells = get_ship(nr, nc)
                cells.extend(ship_cells)
        
        return cells
    
    # Find all ships
    for r in range(10):
        for c in range(10):
            if grid[r][c] == 1 and not visited[r][c]:
                ship = get_ship(r, c)
                ships.append(ship)
    
    # Check ship shapes (must be straight line)
    for ship in ships:
        if len(ship) > 1:
            # Check if all cells are in same row or same column
            rows = [cell[0] for cell in ship]
            cols = [cell[1] for cell in ship]
            
            if len(set(rows)) != 1 and len(set(cols)) != 1:
                return False, "Ships must be straight (not diagonal or bent)"
            
            # Check if cells are consecutive
            if len(set(rows)) == 1:  # Horizontal ship
                cols.sort()
                for i in range(len(cols) - 1):
                    if cols[i + 1] - cols[i] != 1:
                        return False, "Ship cells must be consecutive"
            else:  # Vertical ship
                rows.sort()
                for i in range(len(rows) - 1):
                    if rows[i + 1] - rows[i] != 1:
                        return False, "Ship cells must be consecutive"
    
    # Check ship counts
    ship_sizes = sorted([len(ship) for ship in ships], reverse=True)
    expected = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]
    
    if ship_sizes != expected:
        return False, f"Invalid ship configuration. Expected {expected}, got {ship_sizes}"
    
    # Check ships don't touch (including diagonally)
    for r in range(10):
        for c in range(10):
            if grid[r][c] == 1:
                # Check all 8 surrounding cells
                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        if dr == 0 and dc == 0:
                            continue
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < 10 and 0 <= nc < 10 and grid[nr][nc] == 1:
                            # Check if this neighbor is part of same ship
                            same_ship = False
                            for ship in ships:
                                if (r, c) in ship and (nr, nc) in ship:
                                    same_ship = True
                                    break
                            
                            # If not same ship and touching diagonally, it's invalid
                            if not same_ship and (dr != 0 and dc != 0):
                                return False, f"Ships cannot touch diagonally at ({r},{c}) and ({nr},{nc})"
    
    return True

if __name__ == "__main__":
    for _ in range(12):
        test_map = get_map()
        print(f"Тестовая карта: {set_count + 1}")
        for row in test_map:
            print(row)
        
        if is_valid_ship_placement(test_map):
            print("Расстановка кораблей корректна.")
        set_count += 1