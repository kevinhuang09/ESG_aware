# ESG_aware/strategies/habitual.py

from models import CompanyCar
from .base import BaseStrategy

class HabitualStrategy(BaseStrategy):
    """Habitual Assignment Strategy: Visitor C uses Car A, Visitor D uses Car B"""
    def __init__(self):
        super().__init__(name="Habitual Strategy")

    def assign_cars(self, task: dict, car_a: CompanyCar, car_b: CompanyCar) -> str:
        dist_c = task["Visitor_C"]
        dist_d = task["Visitor_D"]

        car_a.add_trip(dist_c)
        car_b.add_trip(dist_d)

        return f"C -> Car A / D -> Car B"