# 🤖 Week 1: Perceptrons - The Decision-Making Robots!

Imagine you have a tiny robot friend named **Perry**. 

Perry has one job in life: he helps you decide **"Should I go play outside?"** 

Perry is a **Perceptron**—the simplest kind of neural network. Let's learn how Perry works!

---

## 🌟 How Perry the Perceptron Makes Decisions

To make a decision, Perry looks at three things:
1.  **Is it sunny?** ☀️ (Input 1)
2.  **Is it the weekend?** 🗓️ (Input 2)
3.  **Do I have homework?** 📝 (Input 3)

For each question, the answer is either **1 (Yes)** or **0 (No)**.

### ⚖️ The Weights (What Perry Cares About)
Perry doesn't care about all questions equally. He gives a **Weight** (importance) to each question:
*   **Sunny weather** is super important to Perry! He gives it a weight of **+5**.
*   **Weekend** is nice, but not as important. He gives it a weight of **+2**.
*   **Having homework** is a big deal breaker. He gives it a negative weight of **-6**!

### 🎯 The Threshold (The Decision Line)
Perry adds up all the scores. If the final score is **greater than 3** (our **Threshold**), Perry shouts: **"YES, GO PLAY!"** 🎉 If it's 3 or less, Perry says: **"NO, STAY INSIDE!"** 🏠

Let's do some math with Perry:
*   **Scenario A: It is a sunny weekday and you have homework.**
    *   Sunny = 1 ($1 \times 5 = 5$)
    *   Weekend = 0 ($0 \times 2 = 0$)
    *   Homework = 1 ($1 \times -6 = -6$)
    *   **Total Score** = $5 + 0 - 6 = -1$.
    *   Since $-1$ is less than 3, Perry says: **Stay inside!** ❌

*   **Scenario B: It is a sunny weekend and you have no homework.**
    *   Sunny = 1 ($1 \times 5 = 5$)
    *   Weekend = 1 ($1 \times 2 = 2$)
    *   Homework = 0 ($0 \times -6 = 0$)
    *   **Total Score** = $5 + 2 + 0 = 7$.
    *   Since $7$ is greater than 3, Perry says: **Go play!** ✅

---

## 👥 Multilayer Perceptrons: The Referee Team

Sometimes, decisions are too complicated for just one Perry. 

Imagine you want to play a game with your friend. You only want to play if **one** of you is excited, but **not if both** of you are excited (because you'll fight over who goes first) and **not if neither** of you is excited (because that's boring!). 

This is called the **XOR (Exclusive OR) problem**. A single Perry cannot solve this because he can only draw a straight line to split decisions.

To solve this, we build a **Multilayer Perceptron**! This is a team of robots:
1.  **Robot A (The OR Robot)**: Checks if at least one of you wants to play.
2.  **Robot B (The NAND Robot)**: Checks if you are NOT both excited.
3.  **Robot C (The Boss Robot)**: Checks if both Robot A and Robot B say "Yes."

By working together in layers (Input Layer $\rightarrow$ Hidden Layer $\rightarrow$ Output Layer), the team can solve the trickiest puzzles!

---

## 💻 Try it Out!

Open the code in `example-codes/week-1/perceptron.py` and run it to see Perry in action, and to watch the referee team solve the XOR puzzle!
