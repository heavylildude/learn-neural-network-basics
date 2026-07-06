# 🔄 Week 6: Ring Networks & How Your Brain Solves Puzzles

Today, we're looking at some amazing brain designs that help us do math, look at pictures, and solve problems like puzzles!

---

## 📈 1. Slide vs. Stairs (Analog vs. Digital)

What is the difference between a slide and stairs?
*   **Analog** is like a **Slide**: You can slide down to any height you want (like $1.2$ cm, $1.25$ cm, etc.).
*   **Digital** is like **Stairs**: You can only stand on Step 1, Step 2, or Step 3. No stepping in the air between them!

Your brain is a **Hybrid** (a mix of both)!
*   **Inside a single cell**, signals flow smoothly like a slide (Analog).
*   **To send messages to other cells**, it fires sharp electrical clicks: "Zap! Zap!" (Digital).
This mix makes your brain super fast and power-efficient!

---

## ⭕ 2. The Ring Network (The Brain's Compass)

Imagine 8 friends sitting in a circle playing a game. 
*   If you get excited, you gently tap the shoulders of the friends **right next to you** to excite them.
*   But you throw a soft foam ball at the friends **across the circle** to tell them to stay quiet.

This is a **Ring Network**:
*   Close neighbors excite each other.
*   Opposite neighbors inhibit each other.
If you start a signal at one friend, the circle will naturally form a single, focused "bubble" of activity. If you tilt your head, this bubble slides around the ring. This is exactly how your brain keeps track of direction like a compass!

---

## 🧩 3. Constraint Satisfaction (The Puzzle Solver)

Have you ever solved a Sudoku or a jigsaw puzzle?
You have rules (Constraints): E.g., "Two identical colors cannot touch," or "The numbers in this row must be different."

A network solves this by letting all cells talk to each other. They push and pull until they find a state where **nobody is violating the rules**. It's like finding a comfortable way to sit on a couch with your siblings without touching each other's space.

---

## 👁️↔️🧠 4. Bidirectional Perception (The Two-Way Street)

When you see a dark shape in a dim room:
1.  **Eyes to Brain (Bottom-Up)**: "I see a dark, fuzzy shape with ears."
2.  **Brain to Eyes (Top-Down)**: "Based on what I know, that's probably our cat, Whiskers. Let me look for his tail."
3.  **Back and Forth**: Your brain and eyes talk back and forth (bidirectionally) until they agree: "Yes! That is Whiskers!"

Your brain doesn't just passively watch the world; it actively guesses what's there and checks if the eyes agree!

---

## 💻 Try it Out!

Run the Python code in `example-codes/week-6/ring_network_constraint.py` to see a ring network focus a messy signal into a single direction, and a simple puzzle solver find a valid arrangement!
