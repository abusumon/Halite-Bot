from halite.reader import read_board

def read_shipyards(y):
    shipyards = {}
    for _ in range(y):
        flag = input().split()
        key, value = flag
        shipyards[key] = int(value)
    return shipyards

def read_ships(s):
    ships = {}
    for _ in range(s):
        flag = input().split()
        key, *value = flag
        ships[key] = [int(x) for x in value]
    return ships

def read_player():
    banked= int(input())
    y = int(input())
    shipyards = read_shipyards(y)
    s = int(input())
    ships = read_ships(s)
    return [banked, shipyards, ships]

def parse_observation():
    n, p, step = map(int, input().split())
    halite = read_board(n)
    players = []
    for _ in range(p):
        player = read_player()
        players.append(player)

    return {
        "size" : n,
        "step" : step,
        "halite" : halite,
        "players" : players
    }
    