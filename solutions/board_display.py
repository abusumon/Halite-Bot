from halite.board import HaliteBoard
from halite.reader import read_board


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