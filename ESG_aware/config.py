# ESG_aware/config.py

# 司機車輛初始里程數設定 (Odometer)
INITIAL_MILEAGE = {
    "Driver_A": 100.0,
    "Driver_B": 50.0
}

# 碳排放設定
MILEAGE_THRESHOLD = 120.0     # 里程超過門檻 (150)
CARBON_FACTOR_NORMAL = 1.0   # 正常碳排放係數
CARBON_FACTOR_HIGH = 1.1     # 超過門檻之加權碳排放係數 (1.1)

# 預設使用的點位檔案
POINTS_FILE = "points_use1.txt"