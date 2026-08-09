# ESG_aware/strategies/carbon_aware.py

from models import CompanyCar
from .base import BaseStrategy

class CarbonAwareStrategy(BaseStrategy):
    """Carbon-Aware Balanced Strategy: Dynamically minimizes peak mileage between vehicles"""
    def __init__(self):
        super().__init__(name="Carbon-Aware Strategy")

    def assign_cars(self, task: dict, car_a: CompanyCar, car_b: CompanyCar) -> str:
        dist_c = task["Visitor_C"]
        dist_d = task["Visitor_D"]

        # Option 1: C -> A, D -> B
        max_opt1 = max(car_a.current_mileage + dist_c, car_b.current_mileage + dist_d)

        # Option 2: C -> B, D -> A
        max_opt2 = max(car_a.current_mileage + dist_d, car_b.current_mileage + dist_c)

        if max_opt2 < max_opt1:
            car_a.add_trip(dist_d)
            car_b.add_trip(dist_c)
            return "C -> Car B / D -> Car A"
        else:
            car_a.add_trip(dist_c)
            car_b.add_trip(dist_d)
            return "C -> Car A / D -> Car B"