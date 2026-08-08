import numpy as np
import matplotlib.pyplot as plt

def get_random_semicircle_points(radius, count=3, angle_range=(0, np.pi / 2)):
    """在指定半徑與半圓角度範圍內隨機生成點"""
    # 隨機產生角度 theta (單位：弧度)
    angles = np.random.uniform(angle_range[0], angle_range[1], count)
    
    # 計算 x, y 座標
    x = radius * np.cos(angles)
    y = radius * np.sin(angles)
    
    return np.column_stack((x, y))

# 1. 取得半徑 5 的 3 個點 (上半圓)
points_r5 = get_random_semicircle_points(radius=5, count=3)

# 2. 取得半徑 10 的 3 個點 (上半圓)
points_r10 = get_random_semicircle_points(radius=10, count=3)

# 3. 整合為 6 個點的矩陣
all_points = np.vstack((points_r5, points_r10))

print("半徑 5 的點：\n", points_r5)
print("\n半徑 10 的點：\n", points_r10)
print("\n所有 6 個點：\n", all_points)

content = ""
for x, y in all_points:
    content += f"{x} {y}\n"

filename = "points.txt"
with open(filename, "w", encoding = "utf-8") as file:
    file.write(content)

# --- 繪圖驗證 (可選) ---
plt.figure(figsize=(6, 6))
plt.scatter(points_r5[:, 0], points_r5[:, 1], color='red', label='Radius 5')
plt.scatter(points_r10[:, 0], points_r10[:, 1], color='blue', label='Radius 10')

# 畫出半圓參考線
theta_line = np.linspace(0, np.pi, 100)
plt.plot(5 * np.cos(theta_line), 5 * np.sin(theta_line), 'r--', alpha=0.3)
plt.plot(10 * np.cos(theta_line), 10 * np.sin(theta_line), 'b--', alpha=0.3)

plt.axhline(0, color='gray', linestyle=':', alpha=0.5)
plt.axis('equal')
plt.legend()
plt.show()
