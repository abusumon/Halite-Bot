def to_coords(pos, n):
    col = pos % n
    row = (pos - col) // n
    return (row, col)

def to_pos(row, col, n):
    return n * row + col