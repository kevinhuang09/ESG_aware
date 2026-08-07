import math
from typing import List

class Location:
    def __init__(self, loc_id : str, x : float, y : float):
        self.loc_id = loc_id
        self.x = x, self.y = y
    def distance_to(self, other : "Location") -> float:
        return math.hypot(self.x - other.x, self.y - other.y)
    def __repr__(self) -> str:
        return f"Loc({self.loc_id})"

class TaxiDriver:
    def __init__(self, driver_id : str, start_loc : Location):
        self.driver_id = driver_id
        self.start_loc = start_loc
        self.current_loc = start_loc
        self.assigned_route : List[Location] = []
    def total_distance(self) -> float:
        """count driver current total distance"""
        dist = 0.0
        curr = self.sdtart_loc
        for loc in self.assigned_route:
            dist += curr.distance_to(loc)
            curr = loc
        return dist
    def reset(self):
        """reset the condition suit driver to change strategy"""
        self.current_loc = self.start_loc
        self.assigned_route = []
