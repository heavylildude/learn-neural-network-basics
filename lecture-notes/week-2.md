# 👀 Week 2: Perceptrons as Models of Vision

Have you ever looked at a digital screen really, really closely? 🕵️‍♂️ 

You'll see that every picture is made of tiny colored dots called **Pixels**. To a computer, a picture is just a grid of numbers where **1** means "light is ON" and **0** means "light is OFF."

Today, we're going to teach our perceptron friend to **"see"** a simple shape: a **Horizontal Line** (a straight line going left to right)!

---

## 🎨 The 3x3 Pixel Grid

Imagine we have a very small camera that only sees a $3 \times 3$ grid of pixels (9 pixels in total):

```text
[ Pixel 1 ] [ Pixel 2 ] [ Pixel 3 ]  <-- Top Row
[ Pixel 4 ] [ Pixel 5 ] [ Pixel 6 ]  <-- Middle Row
[ Pixel 7 ] [ Pixel 8 ] [ Pixel 9 ]  <-- Bottom Row
```

If we draw a **Horizontal Line** in the middle, the grid looks like this:
```text
 0   0   0
 1   1   1   <-- The line is here!
 0   0   0
```

If we draw a **Vertical Line** in the middle, the grid looks like this:
```text
 0   1   0
 0   1   0   <-- The line is here!
 0   1   0
```

---

## 🕶️ Teaching the Robot to See the Line

We want to build a "Line Detector" perceptron. How do we do that? We set the **Weights** for each pixel!

*   Since we want to detect a horizontal line in the **middle row**, we give Pixels 4, 5, and 6 a **positive weight** of **+3**.
*   We don't want lines in other rows to confuse us, so we give all other pixels a **negative weight** of **-1**.
*   We set our **Threshold** to **5**.

Let's see what happens when the robot looks at different pictures!

### 🗺️ Case 1: The Horizontal Line
```text
0  0  0
1  1  1
0  0  0
```
*   **Top Row**: $0 \times (-1) + 0 \times (-1) + 0 \times (-1) = 0$
*   **Middle Row**: $1 \times 3 + 1 \times 3 + 1 \times 3 = +9$
*   **Bottom Row**: $0 \times (-1) + 0 \times (-1) + 0 \times (-1) = 0$
*   **Total Score** = $9$.
*   Since $9 > 5$, the robot shouts: **"I see a Horizontal Line!"** 🎉

### 🗺️ Case 2: The Vertical Line
```text
0  1  0
0  1  0
0  1  0
```
*   **Top Row**: $0 \times (-1) + 1 \times (-1) + 0 \times (-1) = -1$
*   **Middle Row**: $0 \times 3 + 1 \times 3 + 0 \times 3 = +3$
*   **Bottom Row**: $0 \times (-1) + 1 \times (-1) + 0 \times (-1) = -1$
*   **Total Score** = $-1 + 3 - 1 = 1$.
*   Since $1 \le 5$, the robot says: **"No horizontal line here."** ❌

---

## 🧠 Why is this Cool?
Our eyes do something very similar! In the back of your eye, there are tiny cells that only fire when they see lines of a certain angle. By connecting these line-detector cells together, your brain can see shapes, faces, and the whole world!

---

## 💻 Try it Out!

Run the Python code in `example-codes/week-2/vision_perceptron.py` to see how the computer visualizes the grids and detects lines!
