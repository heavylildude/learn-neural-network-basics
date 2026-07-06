# -*- coding: utf-8 -*-
# 🐕 Week 9: SGD vs. GD & Reinforcement Learning (Cookie Hunt)

import sys
import io
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import random

# --- Part 1: GD vs. SGD (Smooth steps vs. Wobbly steps) ---
print("--- 🥾 Optimization Walk: GD vs. SGD ---")
print("We want to find x = 0. Watch how they walk down the hill:")

x_gd = 10.0
gd_path = []
for step in range(5):
    x_gd -= 0.4 * x_gd
    gd_path.append(f"{x_gd:5.2f}")

x_sgd = 10.0
sgd_path = []
for step in range(5):
    wobble = random.uniform(-1.5, 1.5)
    x_sgd -= 0.4 * (x_sgd + wobble)
    sgd_path.append(f"{x_sgd:5.2f}")

print(f"GD  (Smooth Steps): {' -> '.join(gd_path)}")
print(f"SGD (Wobbly Steps): {' -> '.join(sgd_path)}")
print("💡 Notice how SGD is wobbly (sometimes goes up!), but it still gets close to 0 very fast!\n" + "="*50 + "\n")


# --- Part 2: Reinforcement Learning (The Cookie Hunt) ---
q_table = {
    0: [0.0, 0.0],
    1: [0.0, 0.0],
}

learning_rate = 0.5
discount_factor = 0.9

print("--- 🍪 Reinforcement Learning: Cookie Hunt ---")
print("Before Training, Robot's brain is empty (all values 0.0).")
print(f"  State 0: Go Left expectation = {q_table[0][0]:.1f}, Go Right expectation = {q_table[0][1]:.1f}")
print("Let's train the Robot for 5 learning trips (Episodes)!\n")

for episode in range(1, 6):
    state = 0
    steps = 0
    
    while state != 2 and steps < 10:
        steps += 1
        if random.random() < 0.2:
            action = random.choice([0, 1])
        else:
            action = 0 if q_table[state][0] >= q_table[state][1] else 1
            
        if state == 0:
            if action == 0:
                next_state = 0
                reward = -1.0
            else:
                next_state = 1
                reward = 0.0
        elif state == 1:
            if action == 0:
                next_state = 0
                reward = 0.0
            else:
                next_state = 2
                reward = 10.0
                
        old_value = q_table[state][action]
        if next_state == 2:
            max_future = 0
        else:
            max_future = max(q_table[next_state])
            
        q_table[state][action] = old_value + learning_rate * (reward + discount_factor * max_future - old_value)
        state = next_state

    print(f"Episode {episode} finished!")
    print(f"  State 0 (Start): Go Left: {q_table[0][0]:.2f} (Wall) | Go Right: {q_table[0][1]:.2f} (Path to Cookie)")
    print(f"  State 1 (Room) : Go Left: {q_table[1][0]:.2f} (Back) | Go Right: {q_table[1][1]:.2f} (Get Cookie!)")
    print("-" * 50)

print("\n🎉 Training Complete!")
best_action_at_start = "Go Right" if q_table[0][1] > q_table[0][0] else "Go Left"
print(f"Robot learned that at State 0, it should: **{best_action_at_start}**!")
