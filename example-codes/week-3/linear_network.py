# -*- coding: utf-8 -*-
# 📈 Week 3: Linear Networks - The Candy Predictor

import sys
import io
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Our secret rule is: Candies = 2 * Chores + 1
# We want our computer to learn the '2' (weight) and '1' (bias) from observations.

# Here are the observations (Chores, Candies)
data = [
    (1, 3),
    (2, 5),
    (3, 7),
    (4, 9)
]

# We start with random guesses for weight and bias
weight = 0.5
bias = 0.0

# The Learning Rate is how big of a step we take when adjusting our dials.
learning_rate = 0.05

print("--- 🎛️ Training our Candy Predictor 🎛️ ---")
print(f"Starting values -> Guess Weight: {weight:.2f}, Guess Bias: {bias:.2f}\n")

# We let the computer look at our data 100 times to learn!
for epoch in range(1, 101):
    total_error = 0
    
    # We look at each example
    for chores, actual_candies in data:
        # 1. Make a guess using current dials
        guess = (chores * weight) + bias
        
        # 2. Calculate the mistake (Error)
        error = actual_candies - guess
        total_error += error ** 2 # square error to make all mistakes positive
        
        # 3. Figure out how to adjust the weight and bias (Gradient Descent)
        weight_adjustment = learning_rate * error * chores
        bias_adjustment = learning_rate * error * 1.0
        
        # Apply adjustments
        weight += weight_adjustment
        bias += bias_adjustment
        
    # Print progress every 20 steps
    if epoch % 20 == 0:
        print(f"Step {epoch:3d} | Current Rule: Candies = ({weight:.2f} * Chores) + {bias:.2f} | Average Mistake: {total_error/len(data):.4f}")

print("\n🎉 Training Complete!")
print(f"Final learned rule: Candies = ({weight:.2f} * Chores) + {bias:.2f}")
print("Actual secret rule: Candies = (2.00 * Chores) + 1.00")

# Let's test it on a new number of chores!
new_chores = 5
predicted = (new_chores * weight) + bias
print(f"\n🔮 Testing on {new_chores} chores:")
print(f"   Prediction: {predicted:.2f} candies (Correct Answer: 11)")
