import tkinter as tk
from typing import List
from models import Location, TaxiDriver

def draw_routes_tk(start_loc: Location, target_locations: List[Location], drivers: List[TaxiDriver], title: str = "Spatial Partitioning Strategy"):
    root = tk.Tk()
    root.title(f"ESG Aware - {title}")
    root.geometry("860x820")

    canvas = tk.Canvas(root, width=820, height=780, bg="#FFFFFF")
    canvas.pack(pady=10)

    # 1. 座標轉換與畫布邊界計算
    all_x = [start_loc.x] + [loc.x for loc in target_locations]
    all_y = [start_loc.y] + [loc.y for loc in target_locations]
    max_x, max_y = max(all_x), max(all_y)
    
    scale = min(520 / max(max_x, 1.0), 520 / max(max_y, 1.0))
    offset_x = 90
    offset_y = 650

    def to_canvas(x: float, y: float):
        return offset_x + x * scale, offset_y - y * scale

    # 2. 繪製網格與座標軸
    for i in range(0, int(max(max_x, max_y)) + 3, 2):
        cx, cy = to_canvas(i, i)
        canvas.create_line(70, cy, 760, cy, fill="#F0F0F0", dash=(2, 2))
        canvas.create_line(cx, 60, cx, 650, fill="#F0F0F0", dash=(2, 2))

    canvas.create_line(70, 650, 780, 650, fill="#777777", width=2, arrow=tk.LAST)
    canvas.create_line(70, 650, 70, 50, fill="#777777", width=2, arrow=tk.LAST)

    # 3. 繪製司機路線
    driver_colors = ["#E63946", "#1D3557", "#2A9D8F", "#E9C46A"]
    line_offsets = [(-5, -5), (5, 5), (-8, 8), (8, -8)]

    for idx, driver in enumerate(drivers):
        color = driver_colors[idx % len(driver_colors)]
        dx_off, dy_off = line_offsets[idx % len(line_offsets)]
        full_route = [driver.start_loc] + driver.assigned_route
        
        for i in range(len(full_route) - 1):
            p1, p2 = full_route[i], full_route[i+1]
            x1, y1 = to_canvas(p1.x, p1.y)
            x2, y2 = to_canvas(p2.x, p2.y)
            canvas.create_line(
                x1 + dx_off, y1 + dy_off,
                x2 + dx_off, y2 + dy_off,
                fill=color, width=2.5, arrow=tk.LAST, arrowshape=(10, 12, 5)
            )

    # 4. 繪製站點
    sx, sy = to_canvas(start_loc.x, start_loc.y)
    canvas.create_oval(sx-10, sy-10, sx+10, sy+10, fill="#2A9D8F", outline="black", width=2)
    canvas.create_text(sx-10, sy+25, text=f"{start_loc.loc_id} (0,0)", font=("Arial", 11, "bold"), fill="#2A9D8F")

    label_configs = {
        "P1": (-12, -12, "e"), "P2": (14, 12, "w"), "P3": (12, 12, "w"),
        "P4": (14, 0, "w"), "P5": (0, -18, "s"), "P6": (16, -5, "w")
    }

    for loc in target_locations:
        lx, ly = to_canvas(loc.x, loc.y)
        canvas.create_oval(lx-6, ly-6, lx+6, ly+6, fill="#457B9D", outline="black", width=1.5)
        dx, dy, anchor_pos = label_configs.get(loc.loc_id, (12, -8, "w"))
        canvas.create_text(
            lx + dx, ly + dy, 
            text=f"{loc.loc_id}\n({loc.x:.1f}, {loc.y:.1f})", 
            font=("Arial", 10, "bold"), fill="#1D3557", anchor=anchor_pos
        )

    # 5. 圖例與碳排放數據面板
    leg_x1, leg_y1 = 310, 20
    leg_w, leg_h = 490, 35 + len(drivers) * 32
    canvas.create_rectangle(leg_x1, leg_y1, leg_x1 + leg_w, leg_y1 + leg_h, fill="#F8F9FA", outline="#CCCCCC", width=1.5)
    canvas.create_text(leg_x1 + 15, leg_y1 + 20, text=f"Strategy: {title}", font=("Arial", 11, "bold"), anchor="w")

    total_task_dist = 0.0
    total_fleet_carbon = 0.0

    for idx, driver in enumerate(drivers):
        task_dist = driver.route_distance()
        tot_dist = driver.total_distance()
        carbon = driver.carbon_emissions()
        factor = driver.get_carbon_factor()
        
        total_task_dist += task_dist
        total_fleet_carbon += carbon
        
        color = driver_colors[idx % len(driver_colors)]
        y_pos = leg_y1 + 48 + idx * 28
        
        canvas.create_line(leg_x1 + 15, y_pos, leg_x1 + 55, y_pos, fill=color, width=3, arrow=tk.LAST)
        canvas.create_text(
            leg_x1 + 65, y_pos, 
            text=f"[{driver.driver_id}] Task:{task_dist:.1f} | Tot:{tot_dist:.1f} | Factor:{factor:.1f}x | Carbon:{carbon:.2f}", 
            font=("Arial", 9, "bold"), anchor="w"
        )

    # 底部顯示車隊總里程與總碳排
    canvas.create_text(
        410, 715, 
        text=f"Total Fleet Task Distance: {total_task_dist:.2f}  |  Total Carbon Emissions: {total_fleet_carbon:.2f}", 
        font=("Arial", 13, "bold"), fill="#1D3557"
    )

    root.mainloop()