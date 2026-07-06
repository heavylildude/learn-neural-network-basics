# -*- coding: utf-8 -*-
# 🧠 Week 10: The Grand Brain Mashup (Ring Net + Bidirectional + Constraints)

import sys
import io
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import time

print("--- 🎭 Starting the Super-Brain Dream Team ---")

# Step 1: The Ring Network focuses on the object's location
sensor_spots = [0.1, 0.8, 0.2, 0.0]
print("1. ⭕ Ring Network receives raw sensor data:")
print(f"   Spots: {sensor_spots}")

location = 0
max_val = 0.0
for i in range(len(sensor_spots)):
    if sensor_spots[i] > max_val:
        max_val = sensor_spots[i]
        location = i

print(f"   -> Ring Network focuses attention on Spot #{location}!")
print("-" * 55)

# Step 2: Bidirectional Perception starts with a guess
features_seen = ["Tail", "Fur"]
brain_belief = {"Cat": 0.5, "Dog": 0.5}
print(f"   Eye reports shapes: {features_seen}")
print(f"   Brain's initial belief: Cat: {brain_belief['Cat']:.1f}, Dog: {brain_belief['Dog']:.1f}")
print("-" * 55)

# Step 3: A sound clue arrives
sound = "Woof"
print(f"3. 👂 Ear detects a sound: '{sound}'")
print("-" * 55)

# Step 4: Constraint Satisfaction applies world rules
print("4. 🧩 Constraint Satisfaction checks the rules:")

if sound == "Woof":
    print("   Constraint triggered: 'Woof' cannot come from a 'Cat'!")
    brain_belief["Cat"] = 0.0
    brain_belief["Dog"] = 1.0

print(f"   Belief after checking constraints: Cat: {brain_belief['Cat']:.1f}, Dog: {brain_belief['Dog']:.1f}")
print("-" * 55)

# Step 5: Final Bidirectional Agreement
print("5. 🏆 Final Bidirectional Agreement reached:")
final_animal = "Dog 🐕" if brain_belief["Dog"] > brain_belief["Cat"] else "Cat 🐈"
print(f"   The Super-Brain concludes: The object is a **{final_animal}**!")
