# -*- coding: utf-8 -*-
# 🤫 Week 5: Lateral Inhibition & Optimization Simulation

import sys
import io
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# --- Part 1: Lateral Inhibition ("Be quiet!") ---
neurons = [1.0, 1.5, 0.8, 0.5, 0.2]

def simulate_lateral_inhibition(state):
    inhibition_factor = 0.15
    new_state = []
    
    for i in range(len(state)):
        others_sum = sum(state) - state[i]
        activity = state[i] - (others_sum * inhibition_factor)
        if activity < 0:
            activity = 0.0
        new_state.append(activity)
        
    return new_state

print("--- 🤫 Lateral Inhibition Simulation ---")
print("We start with these activations:")
print("  " + "  ".join([f"{n:.2f}" for n in neurons]))

current_state = list(neurons)
for step in range(1, 6):
    current_state = simulate_lateral_inhibition(current_state)
    print(f"Step {step} -> " + "  ".join([f"{n:.2f}" for n in current_state]))
print("💡 Notice how the slightly stronger neuron (1.50) completely dominates, and others are silenced!\n")


# --- Part 2: Optimization (Finding the Valley of $y = x^2$) ---
x = 10.0
learning_rate = 0.2

print("--- 🏔️ Optimization (Walking Down the Hill) ---")
print(f"We start high up on the hill at x = {x:.2f}")

for step in range(1, 11):
    slope = 2 * x
    x -= learning_rate * slope
    height = x ** 2
    print(f"Step {step:2d} | Our Position x = {x:6.3f} | Current Height (Error) = {height:6.3f}")

print(f"\n🎉 We successfully reached the valley bottom! Final x = {x:.3f} (very close to 0!)")
