def read_board(n):
    halite = []
    for _ in range(n):
        row = list(map(int, input().split()))
        halite.append(row)
    return halite