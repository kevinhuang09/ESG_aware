# ESG_aware/visualization.py

import matplotlib.pyplot as plt
import config
from models import CompanyCar
from strategies import HabitualStrategy, CarbonAwareStrategy

def run_simulation(strategy_cls):
    """Run simulation and record daily mileage history"""
    car_a = CompanyCar("Company Car A", config.INITIAL_MILEAGE["Car_A"])
    car_b = CompanyCar("Company Car B", config.INITIAL_MILEAGE["Car_B"])
    strategy = strategy_cls()

    days = ["Day 1", "Day 2", "Day 3", "Day 4"]
    history_a = [car_a.current_mileage]
    history_b = [car_b.current_mileage]

    for task in config.DAILY_TASKS:
        strategy.assign_cars(task, car_a, car_b)
        history_a.append(car_a.current_mileage)
        history_b.append(car_b.current_mileage)

    return days, history_a, history_b

def annotate_dynamic(ax, days, s_a, s_b):
    """Dynamically adjust text offset based on value comparison to prevent overlap"""
    for i, (va, vb) in enumerate(zip(s_a, s_b)):
        # If Car A is higher or equal, push A up and B down; otherwise swap offsets
        if va >= vb:
            offset_a, offset_b = (0, 7), (0, -15)
        else:
            offset_a, offset_b = (0, -15), (0, 7)

        ax.annotate(f"{va:.0f}", (days[i], va), textcoords="offset points", xytext=offset_a, 
                    ha='center', fontsize=9, fontweight='bold', color='#E63946')
        ax.annotate(f"{vb:.0f}", (days[i], vb), textcoords="offset points", xytext=offset_b, 
                    ha='center', fontsize=9, fontweight='bold', color='#1D3557')

def plot_comparison():
    days, s1_a, s1_b = run_simulation(HabitualStrategy)
    _, s2_a, s2_b = run_simulation(CarbonAwareStrategy)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), sharey=True)
    threshold = config.MILEAGE_THRESHOLD

    # --- Left: Strategy 1 (Habitual Strategy) ---
    ax1.plot(days, s1_a, marker='o', linewidth=2.5, label='Car A', color='#E63946')
    ax1.plot(days, s1_b, marker='s', linewidth=2.5, label='Car B', color='#1D3557')
    ax1.axhline(y=threshold, color='red', linestyle='--', linewidth=1.5, label=f'Threshold ({threshold:.0f} km)')
    ax1.set_title('Strategy 1: Habitual Strategy', fontsize=13, fontweight='bold')
    ax1.set_ylabel('Mileage (km)', fontsize=11)
    ax1.grid(True, linestyle=':', alpha=0.6)
    ax1.legend()
    annotate_dynamic(ax1, days, s1_a, s1_b)

    # --- Right: Strategy 2 (Carbon-Aware Strategy) ---
    ax2.plot(days, s2_a, marker='o', linewidth=2.5, label='Car A', color='#E63946')
    ax2.plot(days, s2_b, marker='s', linewidth=2.5, label='Car B', color='#1D3557')
    ax2.axhline(y=threshold, color='red', linestyle='--', linewidth=1.5, label=f'Threshold ({threshold:.0f} km)')
    ax2.set_title('Strategy 2: Carbon-Aware Strategy', fontsize=13, fontweight='bold')
    ax2.grid(True, linestyle=':', alpha=0.6)
    ax2.legend()
    annotate_dynamic(ax2, days, s2_a, s2_b)

    plt.suptitle('Vehicle Mileage Growth and Threshold Comparison Across Strategies', fontsize=15, fontweight='bold')
    plt.tight_layout()
    
    plt.savefig("strategy_comparison.png", dpi=300)
    print("✅ Chart saved successfully as 'strategy_comparison.png' without overlapping labels!")

    try:
        plt.show()
    except Exception:
        pass

if __name__ == "__main__":
    plot_comparison()