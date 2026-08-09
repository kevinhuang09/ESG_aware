# ESG_aware/config.py

# 車輛初始里程 (公里)
INITIAL_MILEAGE = {
    "Car_A": 10000.0,
    "Car_B": 10000.0
}

# 碳排/保養里程臨界門檻
MILEAGE_THRESHOLD = 10300.0

# 碳排放係數
CARBON_FACTOR_NORMAL = 1.0   # 未超過門檻
CARBON_FACTOR_HIGH = 1.1     # 超過門檻 (加權)

# 每日訪員任務需求 (公里)
DAILY_TASKS = [
    {"day": "第一天", "Visitor_C": 100.0, "Visitor_D": 80.0},
    {"day": "第二天", "Visitor_C": 100.0, "Visitor_D": 60.0},
    {"day": "第三天", "Visitor_C": 120.0, "Visitor_D": 50.0},
]