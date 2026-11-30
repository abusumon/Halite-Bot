class HaliteBoard:
    def __init__(self, board_size, halite,ships_coords):
        self.board_size = board_size
        self.halite = halite
        self.ships_coords = ships_coords
        

    def total_halite(self):
        points = 0
        for row in self.halite:
            for val in row:
                points += val
        return points
    
    def render(self):
        rows = []
        for i in range(self.board_size):
            cells = []
            for j in range(self.board_size):
                if (i, j) in self.ships_coords:
                    cells.append(f"{"S":>4}")
                else:
                    cells.append(f"{self.halite[i][j]:>4}")
            rows.append(" ".join(cells))
        return "\n".join(rows)
            
    
def read_board(n):
    halite = []
    for _ in range(n):
        row = list(map(int, input().split()))
        halite.append(row)
    return halite
            
def read_ships(k):
    coords = set()
    for _ in range(k):
        r, c = map(int, input().split())
        coords.add((r, c))

    return coords
                

if __name__ == "__main__":
    n = int(input())
    halite = read_board(n)
    k = int(input())
    ships = read_ships(k)
    
    b = HaliteBoard(board_size=n, halite=halite, ships_coords=ships)
    print(b.render())
    print(f"Total: {b.total_halite()}")