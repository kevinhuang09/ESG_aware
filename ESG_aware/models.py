# ESG_aware/models.py

class CompanyCar:
    def __init__(self, car_id: str, initial_mileage: float):
        self.car_id = car_id
        self.initial_mileage = initial_mileage
        self.current_mileage = initial_mileage

    def add_trip(self, distance: float):
        """累加本次行駛里程"""
        self.current_mileage += distance

    def total_trip_distance(self) -> float:
        """計算這幾天的累計行駛里程"""
        return self.current_mileage - self.initial_mileage

    def is_exceeded(self, threshold: float) -> bool:
        """檢查是否超過臨界點"""
        return self.current_mileage > threshold

    def get_carbon_factor(self, threshold: float, factor_normal: float, factor_high: float) -> float:
        """取得當前碳排係數"""
        return factor_high if self.is_exceeded(threshold) else factor_normal

    def calculate_carbon(self, threshold: float, factor_normal: float, factor_high: float) -> float:
        """計算總碳排放量"""
        factor = self.get_carbon_factor(threshold, factor_normal, factor_high)
        return self.total_trip_distance() * factor