# -*- coding: utf-8 -*-
# 🧠 Week 8: Hopfield Associative Memory & Conditioning

import sys
import io
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

pattern = [
     1, -1, -1,
    -1,  1, -1,
    -1, -1,  1
]

weights = [[0 for _ in range(9)] for _ in range(9)]
for i in range(9):
    for j in range(9):
        if i == j:
            weights[i][j] = 0
        else:
            weights[i][j] = pattern[i] * pattern[j]

corrupted = [
     1, -1, -1,
    -1,  1, -1,
    -1, -1, -1
]

def print_pattern(pat):
    for r in range(3):
        row_vals = pat[r*3 : (r+1)*3]
        print("  " + " ".join(["■" if v == 1 else "□" for v in row_vals]))

print("--- 🧠 Hopfield Associative Memory Simulation ---")
print("Perfect Memory stored:")
print_pattern(pattern)
print("\nDamaged Pattern we show the computer:")
print_pattern(corrupted)

reconstructed = list(corrupted)
for iteration in range(2):
    for i in range(9):
        score = sum(reconstructed[j] * weights[i][j] for j in range(9))
        reconstructed[i] = 1 if score >= 0 else -1

print("\nRecovered Pattern after reconstruction:")
print_pattern(reconstructed)
print("💡 The network automatically fixed the broken pixel!\n" + "="*40 + "\n")


# --- Part 2: Pavlovian Conditioning ---
print("--- 🔔 Pavlov's Dog Conditioning Simulation ---")

weight_food = 1.0
weight_bell = 0.0

def check_dog(food_active, bell_active):
    saliva_signal = (food_active * weight_food) + (bell_active * weight_bell)
    if saliva_signal > 0.5:
        return "🤤 Salivating (Drooling!)"
    else:
        return "😐 Calm"

print("Before training:")
print(f"  Food only: {check_dog(food_active=1.0, bell_active=0.0)}")
print(f"  Bell only: {check_dog(food_active=0.0, bell_active=1.0)}")

print("\nTraining (ringing bell + showing food):")
for trial in range(1, 6):
    weight_bell += 0.2
    print(f"  Trial {trial}: Connection to bell is growing... (current weight: {weight_bell:.2f})")

print("\nAfter training:")
print(f"  Bell only: {check_dog(food_active=0.0, bell_active=1.0)}")
print("🎉 The dog now connects the Bell to the thought of Food and drools!")
