# -*- coding: utf-8 -*-
# 🔄 Week 6: Ring Networks & Constraint Satisfaction

import sys
import io
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# --- Part 1: The Ring Network Compass ---
nodes = [0.2, 0.8, 0.3, 0.0, 0.1, 0.0, 0.0, 0.1] # noisy starting bump around index 1

def update_ring(state):
    n = len(state)
    new_state = [0.0] * n
    for i in range(n):
        excitation = 0.0
        inhibition = 0.0
        
        for j in range(n):
            dist = min(abs(i - j), n - abs(i - j))
            
            if dist == 0:
                excitation += state[j] * 1.0
            elif dist == 1:
                excitation += state[j] * 0.4
            elif dist >= 3:
                inhibition += state[j] * 0.4
                
        val = state[i] + (excitation - inhibition) * 0.3
        new_state[i] = max(0.0, min(1.5, val))
    return new_state

print("--- ⭕ Ring Network (Direction Compass) ---")
print("Initial noisy direction signal:")
print("  " + "  ".join([f"{v:.2f}" for v in nodes]))

curr = list(nodes)
for step in range(1, 6):
    curr = update_ring(curr)
    print(f"Step {step} -> " + "  ".join([f"{v:.2f}" for v in curr]))
print("💡 Notice how a single, clean bubble of activity forms around index 1 (the direction we are pointing)!\n")


# --- Part 2: Constraint Satisfaction Solver ---
def solve_constraints():
    A, B, C = 1, 1, 1
    print(f"Initial State -> A: {A}, B: {B}, C: {C} (Invalid: A == B and B == C!)")
    
    for step in range(1, 5):
        if A == B:
            A = 1 - B
            print(f"Step {step}.1 -> A flips because it was equal to B. State: A:{A}, B:{B}, C:{C}")
            
        if C == B:
            C = 1 - B
            print(f"Step {step}.2 -> C flips because it was equal to B. State: A:{A}, B:{B}, C:{C}")
            
        if A != B and B != C:
            print(f"🎉 Solved at Step {step}! Final State: A:{A}, B:{B}, C:{C}")
            break

print("--- 🧩 Constraint Satisfaction Puzzle Solver ---")
solve_constraints()
