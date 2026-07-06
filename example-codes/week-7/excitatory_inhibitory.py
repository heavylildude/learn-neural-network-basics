# -*- coding: utf-8 -*-
# 🏎️ Week 7: Excitatory (Gas) & Inhibitory (Brake) Oscillation

import sys
import io
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# E is our Gas Neuron, I is our Brake Neuron
E = 1.0
I = 0.0

dt = 0.2
steps = 25

print("--- 🏎️ Excitatory (🟢 Gas) and Inhibitory (🔴 Brake) Simulation ---")
print("Watch how they chase each other over time in a wave!\n")
print("Time   | Neuron Values  | Wave Plot (🟢 = Gas, 🔴 = Brake)")
print("-" * 65)

for step in range(steps):
    e_change = (0.3 * E - 0.8 * I) * dt
    i_change = (0.8 * E - 0.3 * I) * dt
    
    E += e_change
    I += i_change
    
    width = 30
    min_val = -1.0
    max_val = 1.5
    
    def val_to_idx(val):
        pct = (val - min_val) / (max_val - min_val)
        idx = int(pct * width)
        return max(0, min(width - 1, idx))
    
    e_idx = val_to_idx(E)
    i_idx = val_to_idx(I)
    
    plot_line = [" "] * width
    plot_line[width // 2] = "|"
    
    if e_idx == i_idx:
        plot_line[e_idx] = "🟠"
    else:
        plot_line[e_idx] = "🟢"
        plot_line[i_idx] = "🔴"
        
    plot_str = "".join(plot_line)
    print(f"t={step*dt:3.1f} | E={E:5.2f}, I={I:5.2f} | {plot_str}")
    
print("\n💡 Emojis explained:")
print("   🟢 = Excitatory (Gas)")
print("   🔴 = Inhibitory (Brake)")
print("   🟠 = Both at the same level")
print("   Notice how 🟢 peaks first, which pushes 🔴 up, which then drags 🟢 down!")
