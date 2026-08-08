from typing import List, Dict
from models import TaxiDriver, Location
from strategies.base import BaseStrategy

class SpatialPartitionStrategy(BaseStrategy):
    """
    one machine process inner range
    one machine process outer range
    """
    def __init__(self):
        super().__init__(name = "spatial partitioning strategy")
    def plan_routes(self, drivers : List[TaxiDriver], locations : List[Location]):
        origin = drivers[0].start_loc
        sorted_locations = sorted(locations, key = lambda loc : loc.distance_to(origin))

        mid = len(sorted_locations) // 2
        inner_points = sorted_locations[:mid]
        outer_points = sorted_locations[mid:]

        driver_assignments = {
            drivers[0].driver_id : inner_points,
            drivers[1].driver_id : outer_points
        }
        routes : Dict[str, List[Location]] = {}

        for driver in drivers[:2]:
            assigned_pts = driver_assignments[driver.driver_id]
            route : List[Location] = []

            for pt in assigned_pts:
                route.append(pt)
                route.append(driver.start_loc)
            driver.assigned_route = route
            routes[driver.driver_id] = route
        return routes