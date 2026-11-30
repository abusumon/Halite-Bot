from halite.board import HaliteBoard
from halite.reader import read_board
from halite.geometry import to_coords

def read_ships(k, n):
    coords = set()
    for _ in range(k):
        pos = int(input())
        coords.add(to_coords(pos, n))
    return coords

if __name__ == "__main__":
    n = int(input())
    halite = read_board(n)
    k = int(input())
    ships = read_ships(k,n)
    
    b = HaliteBoard(board_size=n, halite=halite, ships_coords=ships)
    print(b.render())
    print(f"Total: {b.total_halite()}")