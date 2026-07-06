# 📈 Week 3: Linear Networks - The Candy Predictor!

In Week 1 and 2, our robots only gave **"Yes"** or **"No"** answers. But what if we want to guess a **number**? E.g., "How many candies will I get?" 🍬

A **Linear Network** is like a slide or a dial. Instead of jumping from "No" to "Yes", it can output any number (like 1.5, 5, or 100). 

Let's see how a computer learns to make these guesses!

---

## 🍭 The Candy-Chore Secret Rule

Imagine your parents have a secret rule for candies. You don't know the rule, but you have noticed these patterns:
*   If you do **1 chore**, you get **3 candies** ($x=1, y=3$)
*   If you do **2 chores**, you get **5 candies** ($x=2, y=5$)
*   If you do **3 chores**, you get **7 candies** ($x=3, y=7$)

Can you guess the pattern? 
Yes! It is: $\text{Candies} = (2 \times \text{Chores}) + 1$. 
*   **2** is the multiplier (**Weight**).
*   **1** is the free candy you get just for being awesome (**Bias**).

---

## 🎛️ How the Network Learns (The "Hot and Cold" Game)

A Linear Network starts with a random guess because it doesn't know the secret rule yet. 

Let's say it guesses:
*   **Weight** = $1$
*   **Bias** = $0$
*   Rule guess: $\text{Candies} = (1 \times \text{Chores}) + 0$

Now we play the **"Hot and Cold"** game to improve the guess:

1.  **Check Chores = 1**:
    *   The network guesses: $1 \times 1 + 0 = 1$ candy.
    *   But you actually got **3** candies!
    *   **The Mistake (Error)** = $\text{Actual} - \text{Guess} = 3 - 1 = +2$.
    *   Since the error is positive, the network's guess is too "cold" (low). It needs to turn the dials **up**!

2.  **Adjusting the Dials**:
    *   The network nudges the Weight up a little bit (e.g., to $1.5$) and the Bias up (e.g., to $0.5$).

3.  **Try Again**:
    *   It checks the chores again with the new dials. Over time, after seeing enough examples, the dials land exactly on **Weight = 2** and **Bias = 1**.
    *   It found the secret rule! 🏆

---

## 💻 Try it Out!

Run the Python code in `example-codes/week-3/linear_network.py` to see the computer start with a terrible guess and gradually adjust its weight and bias until it finds the exact secret rule!
