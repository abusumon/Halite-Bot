from dataclasses import dataclass
from halite.geometry import to_coords

@dataclass
class Ship:
    id : str
    position : tuple
    cargo : int

@dataclass
class Shipyard:
    id : str
    position : tuple

@dataclass
class Player:
    banked : int
    ships : list
    shipyards : list
    
    @classmethod
    def from_observation(cls, obs, player_index):
        n = obs["size"]
        banked, raw_shipyards, raw_ships = obs["players"][player_index]
        
        ships = []
        for ship_id, (pos, cargo) in raw_ships.items():
            ships.append(Ship(id=ship_id, position=to_coords(pos, n), cargo=cargo))
        
        shipyards = []
        for yard_id, pos in raw_shipyards.items():
            shipyards.append(Shipyard(id=yard_id, position=to_coords(pos, n)))
        
        return cls(banked=banked, ships=ships, shipyards=shipyards)
            