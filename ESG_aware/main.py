# ESG_aware/main.py

import unicodedata
import config
from models import CompanyCar
from strategies import HabitualStrategy, CarbonAwareStrategy

def get_display_width(s: str) -> int:
    """計算字串在 Terminal 上的顯示寬度（全形中文字算 2，半形英數算 1）"""
    return sum(2 if unicodedata.east_asian_width(c) in ('F', 'W') else 1 for c in str(s))

def fmt(s, width: int) -> str:
    """自動補齊空白以維持欄位視覺寬度整齊"""
    s_str = str(s)
    pad = max(0, width - get_display_width(s_str))
    return s_str + ' ' * pad

def main():
    # ==========================================================
    # 策略切換（取消註解欲使用的策略）
    # ==========================================================
    # strategy = HabitualStrategy()      # 策略一：習慣用車策略
    strategy = CarbonAwareStrategy()   # 策略二：低碳平衡策略
    # ==========================================================

    car_a = CompanyCar("公用車 A", config.INITIAL_MILEAGE["Car_A"])
    car_b = CompanyCar("公用車 B", config.INITIAL_MILEAGE["Car_B"])

    print(f"=== 執行策略：{strategy.name} ===\n")
    
    # 定義欄位標題與視覺寬度
    headers = ["日期", "車 A 目前里程", "車 B 目前里程", "訪員 C 下次里程", "訪員 D 下次里程", "決策"]
    widths = [8, 16, 16, 16, 16, 35]

    # 印出表頭
    header_line = " | ".join(fmt(h, w) for h, w in zip(headers, widths))
    print(header_line)
    print("-" * get_display_width(header_line))

    # 印出每日紀錄
    for task in config.DAILY_TASKS:
        day_str = task["day"]
        c_dist = task["Visitor_C"]
        d_dist = task["Visitor_D"]
        
        cur_a, cur_b = car_a.current_mileage, car_b.current_mileage
        decision = strategy.assign_cars(task, car_a, car_b)

        row = [
            day_str,
            f"{cur_a:.0f}",
            f"{cur_b:.0f}",
            f"{c_dist:.0f}",
            f"{d_dist:.0f}",
            decision
        ]
        print(" | ".join(fmt(val, w) for val, w in zip(row, widths)))

    # 印出第四天狀態
    row_day4 = ["第四天", f"{car_a.current_mileage:.0f}", f"{car_b.current_mileage:.0f}", "-", "-", "-"]
    print(" | ".join(fmt(val, w) for val, w in zip(row_day4, widths)))
    print("=" * get_display_width(header_line))

    # 門檻結果評估（使用迴圈確保公用車 A 與 B 均會被印出）
    threshold = config.MILEAGE_THRESHOLD
    print(f"\n【最終碳排結果分析】")
    for car in [car_a, car_b]:
        res = f"{'超過' if car.is_exceeded(threshold) else '沒超過'} {threshold:.0f} 臨界點"
        print(f"{car.car_id}: 最終里程 {car.current_mileage:.0f} km -> {res}")

if __name__ == "__main__":
    main()