import os
from models import Location, TaxiDriver
from visualization import plot_locations
from strategies import spatial_cut

def load_locations(filename : str = "points.txt") -> list[Location]:
    """
    from file read target points infromation
    """
    if not os.path.exists(filename):
        raise FileNotFoundError(f"not found {filename}")

    locations = []
    with open(filename, "r", encoding = "utf-8") as file:
        for i, line in enumerate(file, start = 1):
            if line:
                x_str, y_str = line.strip().split()
                locations.append(Location(loc_id = f"P{i}", x = float(x_str), y = float(y_str)))
        return locations
def main():
    start_loc = Location(loc_id = "Start", x = 0.0, y = 0.0)
    target_locations = load_locations("points_use1.txt")
    plot_locations(start_loc, target_locations)

if __name__ == "__main__":
    main()