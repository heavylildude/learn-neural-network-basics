# -*- coding: utf-8 -*-
# 👀 Week 2: Perceptrons as Models of Vision

import sys
import io
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Let's represent our 3x3 grid as a list of lists.
# 1 means the pixel is ON (white/light), 0 means the pixel is OFF (black/dark).

horizontal_line_grid = [
    [0, 0, 0],
    [1, 1, 1],  # <-- Horizontal line in the middle row!
    [0, 0, 0]
]

vertical_line_grid = [
    [0, 1, 0],
    [0, 1, 0],  # <-- Vertical line in the middle column!
    [0, 1, 0]
]

random_grid = [
    [1, 0, 1],
    [0, 1, 0],
    [1, 0, 1]
]

# We define the weights for our 3x3 perceptron.
# Pixels in the middle row get positive weights (+3).
# All other pixels get negative weights (-1).
weights = [
    [-1, -1, -1],  # Top row weights
    [ 3,  3,  3],  # Middle row weights
    [-1, -1, -1]   # Bottom row weights
]

threshold = 5

def check_for_horizontal_line(grid):
    score = 0
    # Let's multiply each pixel by its weight and add it to the score!
    for r in range(3):
        for c in range(3):
            pixel_value = grid[r][c]
            pixel_weight = weights[r][c]
            score += pixel_value * pixel_weight
            
    # Print the grid to make it look nice
    print("Looking at this image:")
    for row in grid:
        # Convert 1 to '■' (filled square) and 0 to '□' (empty square)
        visual_row = " ".join(["■" if val == 1 else "□" for val in row])
        print(f"  {visual_row}")
        
    print(f"Calculated Score: {score} (Needs > {threshold} to detect a horizontal line)")
    
    if score > threshold:
        print("🎉 Decision: YES! A horizontal line detected!")
    else:
        print("❌ Decision: NO horizontal line detected.")
    print("-" * 40)

# Let's test all three grids!
print("--- 🕶️ Running the Vision Perceptron 🕶️ ---\n")
check_for_horizontal_line(horizontal_line_grid)
check_for_horizontal_line(vertical_line_grid)
check_for_horizontal_line(random_grid)
