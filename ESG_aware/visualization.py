import matplotlib.pyplot as plt
from typing import List
from models import Location

def plot_locations(start_loc : Location, target_locations : List[Location], title : str = "ESG aware - Locations Overview"):
    """
    draw all start point and all points
    """
    plt.figure(figsize = (8, 8))

    # draw point - green point
    plt.scatter(
        start_loc.x, start_loc.y, 
        color="green", s=200, marker="*", zorder=5, label=f"Start: {start_loc.loc_id}"
    )
    plt.text(
        start_loc.x + 0.2, start_loc.y + 0.2, 
        f"{start_loc.loc_id} (0,0)", fontsize=11, fontweight="bold", color="green"
    )

    # draw target points - blue point
    x_coords = [loc.x for loc in target_locations]
    y_coords = [loc.y for loc in target_locations]

    plt.scatter(
        x_coords, y_coords, 
        color="blue", s=90, marker="o", zorder=4, label=f"Targets ({len(target_locations)})"
    )

    # write all points coordinates
    for loc in target_locations:
        plt.text(
            loc.x + 0.2, loc.y + 0.2, 
            f"{loc.loc_id} ({loc.x:.2f}, {loc.y:.2f})", fontsize=9
        )

    # picture format setting
    plt.axhline(0, color="gray", linestyle="--", alpha=0.4)
    plt.axvline(0, color="gray", linestyle="--", alpha=0.4)
    plt.grid(True, linestyle=":", alpha=0.6)

    plt.title(title, fontsize=14)
    plt.xlabel("X Coordinate")
    plt.ylabel("Y Coordinate")
    plt.axis("equal")
    plt.legend(loc="upper right")

    plt.show()