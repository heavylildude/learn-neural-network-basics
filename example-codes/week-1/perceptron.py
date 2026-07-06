# -*- coding: utf-8 -*-
# 🤖 Week 1: Perceptrons - The Decision-Making Robots

import sys
import io
# Make sure Windows terminal supports printing emojis
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# --- part 1: Meet Perry the Perceptron! ---
def perry_the_perceptron(sunny, weekend, homework):
    # These are Perry's weights (how much he cares about each thing)
    weight_sunny = 5
    weight_weekend = 2
    weight_homework = -6
    
    # This is Perry's threshold (the score we need to beat)
    threshold = 3
    
    # Perry calculates the score!
    score = (sunny * weight_sunny) + (weekend * weight_weekend) + (homework * weight_homework)
    
    print(f"☀️ Sunny: {sunny} | 🗓️ Weekend: {weekend} | 📝 Homework: {homework}")
    print(f"   Perry's Score: {score}")
    
    # Perry makes the decision
    if score > threshold:
        return "✅ Perry says: YES, GO PLAY outside!"
    else:
        return "🏠 Perry says: NO, stay inside!"

print("--- 🌟 Testing Perry the Perceptron 🌟 ---")
# Let's test a sunny day, weekday, with homework
decision1 = perry_the_perceptron(sunny=1, weekend=0, homework=1)
print(decision1)
print()

# Let's test a sunny weekend day, no homework
decision2 = perry_the_perceptron(sunny=1, weekend=1, homework=0)
print(decision2)
print("\n" + "="*40 + "\n")


# --- Part 2: The Referee Team (Multilayer Perceptron) for XOR ---
# We want to play only if ONE of us wants to play, but not both and not neither!

# 1. The OR Robot: Returns 1 if at least one person wants to play
def robot_or(me, friend):
    # Weights: 1, 1; Threshold: 0.5 (need at least one 1 to exceed 0.5)
    score = me * 1 + friend * 1
    return 1 if score >= 1 else 0

# 2. The NAND Robot: Returns 1 if NOT BOTH are excited
def robot_nand(me, friend):
    # Weights: -1, -1; Threshold: -1.5 (if both are 1, score is -2 which is less than -1.5, returning 0)
    score = me * -1 + friend * -1
    return 1 if score > -1.5 else 0

# 3. The Boss Robot (AND Robot): Returns 1 if both OR Robot and NAND Robot say YES
def robot_and(input_a, input_b):
    # Weights: 1, 1; Threshold: 1.5 (need both to be 1 to exceed 1.5)
    score = input_a * 1 + input_b * 1
    return 1 if score >= 2 else 0

# Now, we combine them into a team!
def play_game_team(me, friend):
    # Layer 1: The two helpers look at the inputs
    say_or = robot_or(me, friend)
    say_nand = robot_nand(me, friend)
    
    # Layer 2: The boss looks at what the helpers decided
    final_decision = robot_and(say_or, say_nand)
    
    return final_decision

print("--- 👥 Testing the XOR Referee Team ---")
# Let's see all combinations!
for me in [0, 1]:
    for friend in [0, 1]:
        result = play_game_team(me, friend)
        emoji = "🎮 Play Game!" if result == 1 else "💤 Don't Play"
        print(f"Me: {me} | Friend: {friend} ---> Team Decision: {emoji}")
