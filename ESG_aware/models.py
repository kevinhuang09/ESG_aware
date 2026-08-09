import math
from typing import List
import config

class Location:
    def __init__(self, loc_id: str, x: float, y: float):
        self.loc_id = loc_id
        self.x, self.y = x, y

    def distance_to(self, other: "Location") -> float:
        return math.hypot(self.x - other.x, self.y - other.y)

    def __repr__(self) -> str:
        return f"Loc({self.loc_id})"

class TaxiDriver:
    def __init__(self, driver_id: str, start_loc: Location, initial_mileage: float = 0.0):
        self.driver_id = driver_id
        self.start_loc = start_loc
        self.current_loc = start_loc
        self.assigned_route: List[Location] = []
        self.initial_mileage = initial_mileage

    def route_distance(self) -> float:
        """計算本次派單任務產生的里程數"""
        dist = 0.0
        curr = self.start_loc
        for loc in self.assigned_route:
            dist += curr.distance_to(loc)
            curr = loc
        return dist

    def total_distance(self) -> float:
        """車輛累計總里程 = 初始里程 + 本次任務里程"""
        return self.initial_mileage + self.route_distance()

    def get_carbon_factor(self) -> float:
        """判斷碳排放加權係數：當總里程 > 門檻 (150) 時為 1.1，否則為 1.0"""
        if self.total_distance() > config.MILEAGE_THRESHOLD:
            return config.CARBON_FACTOR_HIGH
        return config.CARBON_FACTOR_NORMAL

    def carbon_emissions(self) -> float:
        """計算本次任務碳排放量 = 本次任務里程 * 碳排放加權係數"""
        return self.route_distance() * self.get_carbon_factor()

    def reset(self):
        """重置司機任務狀態以利更換策略"""
        self.current_loc = self.start_loc
        self.assigned_route = []