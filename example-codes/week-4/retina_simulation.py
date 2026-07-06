# -*- coding: utf-8 -*-
# 👁️ Week 4: The Retina - Edge Detector Simulation

import sys
import io
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Let's create a 6x6 image. It contains a bright square in the middle!
# 1 means Bright, 0 means Dark.
image = [
    [0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0]
]

# We define the Center-Surround filter (donut shape)
# Center is +8, surroundings are -1
filter_kernel = [
    [-1, -1, -1],
    [-1,  8, -1],
    [-1, -1, -1]
]

def apply_retina_filter(img):
    height = len(img)
    width = len(img[0])
    
    # We will output a 4x4 image (since we can't easily center the 3x3 filter on the edges)
    output_grid = [[0 for _ in range(width - 2)] for _ in range(height - 2)]
    
    for r in range(1, height - 1):
        for c in range(1, width - 1):
            score = 0
            # Apply the filter on the 3x3 patch around pixel (r, c)
            for fr in range(3):
                for fc in range(3):
                    img_pixel = img[r - 1 + fr][c - 1 + fc]
                    kernel_val = filter_kernel[fr][fc]
                    score += img_pixel * kernel_val
            output_grid[r-1][c-1] = score
            
    return output_grid

print("--- 📸 Original Image (Square Shape) ---")
for row in image:
    print(" ".join(["■" if val == 1 else "□" for val in row]))
print()

output = apply_retina_filter(image)

print("--- ⚙️ Retina Filter Output (High values = detected edges) ---")
for row in output:
    formatted_row = [f"{val:2d}" for val in row]
    print("  " + "  ".join(formatted_row))
    
print("\n🔍 Notice how the inner solid parts (which were 1s) became 0 or negative!")
print("   Only the outer borders of the square remain bright (positive values like 4 or 5)!")
