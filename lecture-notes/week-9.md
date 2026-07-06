# 🐕 Week 9: Treats, Puppies, and Fast-Walking down Hills

Today we are learning about how computers learn to play games (like Chess or Mario) and how they can do math super fast!

---

## 🎲 1. Stochastic Gradient Descent (SGD) - The Fast Explorer

In Week 3, we learned how to walk down a hill by checking all our data points. But what if we have billions of data points? Checking all of them before taking a single step would take years!

*   **Normal Gradient Descent**: You look at every single piece of homework in the classroom, calculate the average grade, and then adjust the teaching. (Very slow!)
*   **Stochastic Gradient Descent (SGD)**: You grab **one random** homework, check it, and immediately make a change. Then you grab another random one and change again. 

It is a bit wobbly and zig-zags a lot, but it is **super fast**! It is like running down a hill taking quick, wobbly steps instead of stopping to measure the slope with a level every time.

---

## 🍪 2. Reinforcement Learning (Puppy Training)

How do you teach a puppy to fetch a ball? 
You can't explain it in words. You can't show it code. 
Instead, you play the **Reward Game**:
1.  If the puppy runs towards the ball: **"Good boy!" + Cookie 🍪 (+1 reward)**
2.  If the puppy bites your shoe: **"No!" + No cookie ❌ (-1 reward)**

This is **Reinforcement Learning (RL)**:
*   **Agent**: The puppy (the computer).
*   **Environment**: The house.
*   **Actions**: Run, jump, bite, sleep.
*   **Reward**: Cookies or scoldings.

The computer plays the game millions of times, trying random things. Whenever it gets a "cookie" (reward), it remembers what action it just did and does it more. Whenever it gets a "no cookie" (penalty), it avoids that action. Soon, the computer plays perfectly!

---

## 💻 Try it Out!

Run the Python code in `example-codes/week-9/reinforcement_learning_sgd.py` to see:
1.  A comparison of normal Gradient Descent vs. wobbly but fast Stochastic Gradient Descent (SGD).
2.  A mini Reinforcement Learning robot learning how to navigate a maze to get a cookie!
