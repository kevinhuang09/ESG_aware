import os
from models import Location, TaxiDriver
from visualization import plot_locations
from strategies import SpatialPartitionStrategy

def load_locations(filename: str = "points.txt") -> list[Location]:
    """
    從檔案讀取目標點位資訊
    """
    if not os.path.exists(filename):
        raise FileNotFoundError(f"not found {filename}")

    locations = []
    with open(filename, "r", encoding="utf-8") as file:
        for i, line in enumerate(file, start=1):
            line_str = line.strip()
            if line_str:
                x_str, y_str = line_str.split()
                locations.append(Location(loc_id=f"P{i}", x=float(x_str), y=float(y_str)))
    return locations

def main():
    # 1. 初始化原點與載入地點
    start_loc = Location(loc_id="Start", x=0.0, y=0.0)
    target_locations = load_locations("points_use1.txt")

    # 繪製靜態點位圖
    plot_locations(start_loc, target_locations)

    # 2. 建立兩位司機
    driver_a = TaxiDriver(driver_id="Driver_A", start_loc=start_loc)
    driver_b = TaxiDriver(driver_id="Driver_B", start_loc=start_loc)
    drivers = [driver_a, driver_b]

    # 3. 執行區域分工策略
    strategy = SpatialPartitionStrategy()
    routes = strategy.plan_routes(drivers, target_locations)

    # 4. 輸出計算結果
    print("=" * 50)
    print(f"📌 執行策略: {strategy.name}")
    print("=" * 50)

    for driver in drivers:
        route_str = " -> ".join([loc.loc_id for loc in driver.assigned_route])
        print(f"🚕 [{driver.driver_id}] 路線: Start -> {route_str}")
        print(f"📏 [{driver.driver_id}] 總行駛里程: {driver.total_distance():.2f}")
        print("-" * 50)

    total_fleet_dist = sum(d.total_distance() for d in drivers)
    print(f"📊 車隊總行駛里程: {total_fleet_dist:.2f}")

if __name__ == "__main__":
    main()