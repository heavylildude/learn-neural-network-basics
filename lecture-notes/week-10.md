# 🧠 Week 10: The Grand Brain Mashup! 🧩

Welcome to the ultimate challenge! In Week 6, we met four different brain structures. Today, we are putting them all together into a **single super-brain system**! 

We want our computer to recognize a mysterious object in a dark, noisy room. Here is how our three brain components work together:

---

## 🤝 The Super-Brain Dream Team

Imagine three helpers working together:

1.  **Helper 1: The Ring Network (Where is it?)** ⭕
    *   It looks at a blurry sweep of the room and focuses our attention on the exact spot where the object is, silencing the background static.
2.  **Helper 2: Bidirectional Perception (What is it?)** 👁️↔️🧠
    *   The eye sends the shapes (e.g., "pointy ears"), and the brain sends back predictions ("maybe a cat?"). They negotiate.
3.  **Helper 3: Constraint Satisfaction (Does it make sense?)** 🧩
    *   It checks the rules of the world. E.g., "If it is a cat, it should bark 0% of the time, and meow 100% of the time. If we hear a bark, it CANNOT be a cat!"

---

## 🎭 The Back-and-Forth Game in Action

Here is how the super-brain resolves a mystery:

*   **Step 1**: The camera detects a blurry bump. The **Ring Network** highlights index 3 as the location of the object.
*   **Step 2**: The eye looks closely at index 3 and sees "four legs and a tail". The brain's **Top-Down** guess says: "Could be a Cat or a Dog."
*   **Step 3**: The ears hear a sound: **"Woof!"**
*   **Step 4**: **Constraint Satisfaction** runs its rules:
    *   Rule: $\text{Animal} == \text{Cat} \rightarrow \text{Sound} == \text{Meow}$.
    *   Rule: $\text{Animal} == \text{Dog} \rightarrow \text{Sound} == \text{Woof}$.
    *   Since the sound is "Woof", the network forces the animal label to shift to "Dog".
*   **Step 5**: **Bidirectional Perception** updates the final guess: **"It's a Dog!"** 🐕

By working together, the helpers solve the mystery in a fraction of a second!

---

## 💻 Try it Out!

Run the Python code in `example-codes/week-10/hybrid_bidirectional.py` to see the complete, unified super-brain resolve a noisy input into a clear recognition of a dog!
