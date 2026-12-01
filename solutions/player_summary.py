from halite.parser import parse_observation
from halite.entities import Player

if __name__ == "__main__":
    obs = parse_observation()
    k = int(input())
    player = Player.from_observation(obs, k)
    
    print(f"Banked: {player.banked}")
    
    print(f"Ships: {len(player.ships)}")
    for ship in player.ships:
        row, col = ship.position
        print(f"{ship.id} {row} {col} {ship.cargo}")
    
    print(f"Shipyards: {len(player.shipyards)}")
    for yard in player.shipyards:
        row, col = yard.position
        print(f"{yard.id} {row} {col}")