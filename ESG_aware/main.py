import os
import config
from models import Location, TaxiDriver
from strategies.spatial_cut import SpatialPartitionStrategy
from strategies.carbon_aware import CarbonAwareStrategy
from tk_visualization import draw_routes_tk

def load_locations(filename: str = config.POINTS_FILE) -> list[Location]:
    if not os.path.exists(filename):
        raise FileNotFoundError(f"not found {filename}")

    locations = []
    with open(filename, "r", encoding="utf-8") as file:
        for i, line in enumerate(file, start=1):
            line = line.strip()
            if line:
                x_str, y_str = line.split()
                locations.append(Location(loc_id=f"P{i}", x=float(x_str), y=float(y_str)))
    return locations

def main():
    start_loc = Location(loc_id="Start", x=0.0, y=0.0)
    target_locations = load_locations(config.POINTS_FILE)
    
    driver_a = TaxiDriver("Driver_A", start_loc, config.INITIAL_MILEAGE.get("Driver_A", 0.0))
    driver_b = TaxiDriver("Driver_B", start_loc, config.INITIAL_MILEAGE.get("Driver_B", 0.0))
    drivers = [driver_a, driver_b]

    # 切換策略：改用 CarbonAwareStrategy
    # strategy = SpatialPartitionStrategy()
    strategy = CarbonAwareStrategy()
    strategy.plan_routes(drivers, target_locations)

    print(f"執行策略: {strategy.name}")
    print("=" * 65)
    for driver in drivers:
        route_str = " -> ".join([loc.loc_id for loc in [start_loc] + driver.assigned_route])
        print(f"🚕 [{driver.driver_id}] 路線: {route_str}")
        print(f"   初始里程: {driver.initial_mileage:.2f} | 本次里程: {driver.route_distance():.2f} | 總里程: {driver.total_distance():.2f}")
        print(f"   碳排係數: {driver.get_carbon_factor():.1f}x | 碳排放量: {driver.carbon_emissions():.2f}")
        print("-" * 65)

    total_task_dist = sum(d.route_distance() for d in drivers)
    total_carbon = sum(d.carbon_emissions() for d in drivers)
    print(f"📊 車隊總任務里程: {total_task_dist:.2f}")
    print(f"🌱 車隊總碳排放量: {total_carbon:.2f}\n")

    draw_routes_tk(start_loc, target_locations, drivers, title=strategy.name)

if __name__ == "__main__":
    main()