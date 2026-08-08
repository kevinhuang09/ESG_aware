# 🚖 Taxi Routing System - 雙司機派單與路徑規劃模擬器

本專案是一個基於 Python 3.11.0 開發的計程車路徑規劃與派單模擬系統。系統模擬兩位計程車司機（Driver A, Driver B）服務六個指定地點的派單情境，並透過軟體設計模式中的**策略模式（Strategy Pattern）**，實作與比較兩種不同的派單與路線規劃演算法。

---

## 📌 系統特點

- **模組化架構**：將資料模型（`models.py`）、策略介面與演算法（`strategies/`）及執行流程（`main.py`）完全解耦。
- **策略模式 (Strategy Pattern)**：便於未來彈性擴充第 3 種或更多派單演算法，無需修改既存邏輯。
- **多策略對比**：一次執行即可輸出並比較不同策略下各司機的行駛路線與車隊總里程數。

---

## 🛠 系統環境需求

- **Python Version**: `3.11.0`
- **Environment Name**: `ESG_aware`
- **外掛依賴 (Dependencies)**:
  - **第三方套件**：
    - `numpy`
    - `matplotlib`
  - **Python 標準庫**：`typing`, `abc`, `math`
  - **安裝指令**：
    ```bash
    mamba install numpy matplotlib
    ```

---

## 📂 專案目錄結構

```text
taxi_routing/
├── models.py                   # 核心資料模型 (Location, TaxiDriver)
├── strategies/                 # 派單與路徑規劃策略模組
│   ├── __init__.py             # 模組初始化與對外介面匯出
│   ├── base.py                 # 策略抽象基類 (BaseStrategy)
│   ├── spatial.py              # 策略一：區域分工策略 (Spatial Partitioning)
│   └── dynamic_greedy.py       # 策略二：動態貪婪策略 (Dynamic Greedy)
├── main.py                     # 系統執行主程式入口
└── README.md                   # 專案說明文件
