"""Arlab Surface Detection Heatmapper

Map AR surface detection confidence on a room grid

Author: Shabd Vyas - AI Engineer
Website: https://shabdvyas.in
LinkedIn: https://www.linkedin.com/in/shabdvyas
Standard library only. Run: python3 arlab_surface_detection_heatmapper.py
"""

ROWS = ['Floor', 'Table', 'Wall', 'Sofa', 'Desk', 'Window']  # zone labels, one per grid row
GRID = [[76, 12, 70, 65, 20, 79], [37, 18, 18, 43, 39, 38], [42, 66, 63, 58, 53, 28], [68, 61, 38, 20, 28, 45], [28, 42, 45, 9, 33, 34], [19, 77, 56, 86, 17, 14]]  # confidence values (%), 6x6


def row_averages(grid):
    return [round(sum(row) / len(row), 2) for row in grid]


def column_averages(grid):
    return [round(sum(grid[r][c] for r in range(len(grid))) / len(grid), 2)
            for c in range(len(grid[0]))]


def heat_char(value, low, high):
    shades = " .:-=+*#%@"
    if high == low:
        return shades[0]
    idx = int((value - low) / (high - low) * (len(shades) - 1))
    return shades[idx]


def main():
    print("Arlab Surface Detection Heatmapper")
    flat = [v for row in GRID for v in row]
    low, high = min(flat), max(flat)
    print(f"confidence range: {low} to {high} % | "
          f"overall average {sum(flat)/len(flat):.2f} %")
    print("-" * 60)
    for label, row in zip(ROWS, GRID):
        cells = " ".join(f"{v:>5}" for v in row)
        shade = "".join(heat_char(v, low, high) * 3 for v in row)
        print(f"  {label:<16} {cells}   |{shade}|")
    print("-" * 60)
    for label, avg in zip(ROWS, row_averages(GRID)):
        print(f"  {label:<16} average {avg} %")
    print("Column averages:", column_averages(GRID))
    hot_r = max(range(len(GRID)), key=lambda r: max(GRID[r]))
    hot_c = GRID[hot_r].index(max(GRID[hot_r]))
    print(f"Hotspot: {ROWS[hot_r]} column {hot_c + 1} at {GRID[hot_r][hot_c]} %")


if __name__ == "__main__":
    main()
