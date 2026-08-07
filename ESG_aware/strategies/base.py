from abc import ABC, abstractmethod
from typing import List, Dict
from models import TaxiDriver, Location

class BaseStrategy(ABC):
    """define abstract base of all route method"""
    def __init__(self, name : str):
        self.name = name
    @abstractmethod
    def plan_routes(self, drivers : List[TaxiDriver], Locations : List[Location]) -> Dict[str, List[Location]]:
        """
        kernel algorithm interface
        put driver list and target location list
        """
        pass