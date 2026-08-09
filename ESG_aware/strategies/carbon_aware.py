from typing import List, Dict
import config
from models import TaxiDriver, Location
from .base import BaseStrategy

class CarbonAwareStrategy(BaseStrategy):
    """
    低碳優先策略：
    每當要指派一個地點時，試算派給 Driver_A 與 Driver_B 後的「車隊總碳排放增量」，
    優先選擇讓碳排增量最低的司機，防止司機總里程爆表超過 150 門檻。
    """
    def __init__(self):
        super().__init__(name="carbon-aware strategy")

    def plan_routes(self, drivers: List[TaxiDriver], locations: List[Location]) -> Dict[str, List[Location]]:
        # 重置司機目前的派單狀態
        for driver in drivers:
            driver.reset()

        routes: Dict[str, List[Location]] = {driver.driver_id: [] for driver in drivers}

        # 優先處理距離較遠的點位
        sorted_locations = sorted(
            locations, 
            key=lambda loc: loc.distance_to(drivers[0].start_loc), 
            reverse=True
        )

        for loc in sorted_locations:
            best_driver = None
            min_carbon_increase = float("inf")

            for driver in drivers:
                # 1. 模擬將該點位（來回往返）納入該司機路線
                round_trip_dist = loc.distance_to(driver.start_loc) * 2
                simulated_route_dist = driver.route_distance() + round_trip_dist
                simulated_total_dist = driver.initial_mileage + simulated_route_dist

                # 2. 判斷模擬後的碳排放係數 (是否超過 150 門檻)
                simulated_factor = (
                    config.CARBON_FACTOR_HIGH 
                    if simulated_total_dist > config.MILEAGE_THRESHOLD 
                    else config.CARBON_FACTOR_NORMAL
                )

                # 3. 計算該司機新增此任務後的「碳排放增量」
                current_carbon = driver.carbon_emissions()
                simulated_carbon = simulated_route_dist * simulated_factor
                carbon_increase = simulated_carbon - current_carbon

                # 4. 尋找碳排增量最小的司機
                if carbon_increase < min_carbon_increase:
                    min_carbon_increase = carbon_increase
                    best_driver = driver

            # 將點位正式派給最省碳的司機
            if best_driver:
                best_driver.assigned_route.extend([loc, best_driver.start_loc])
                routes[best_driver.driver_id] = best_driver.assigned_route

        return routes