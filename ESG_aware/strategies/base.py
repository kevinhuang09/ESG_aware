# ESG_aware/strategies/base.py

from abc import ABC, abstractmethod
from models import CompanyCar

class BaseStrategy(ABC):
    """公用車派單策略抽象基類"""
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def assign_cars(self, task: dict, car_a: CompanyCar, car_b: CompanyCar) -> str:
        """派單與里程計算介面"""
        pass