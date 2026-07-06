# 🎢 Week 7: The Gas and Brake Pedals of the Brain!

Today we are learning about why the brain doesn't just sit still, and how it keeps itself from exploding with energy!

---

## 🎢 1. Hamiltonian Dynamics (The Swing/Skateboard)

Imagine you are on a skateboard in a half-pipe bowl. 
*   If you start at the top, you slide down, gaining speed (**Kinetic Energy**).
*   Your speed carries you up the other side, where you slow down (**Potential Energy**).
*   Then you slide back down and repeat!

In physics and math, this conservation of energy is called **Hamiltonian Dynamics**. 
In the brain, some networks are designed like a skateboard bowl—signals don't just stop; they swing back and forth in a beautiful, natural rhythm (like your breathing or your heartbeat!).

---

## 🏎️ 2. Excitatory & Inhibitory (Gas and Brake)

If you drive a car, you need two pedals:
1.  **Excitatory Neurons (The Gas Pedal)**: They say **"GO! GO! GO!"** and excite other cells. 🏎️
2.  **Inhibitory Neurons (The Brake Pedal)**: They say **"STOP! STOP!"** and quiet down other cells. 🛑

If you only had a gas pedal, the car would crash (in the brain, too much excitation causes a seizure). If you only had a brake pedal, the car would never move (the brain would go to sleep). 

By balancing the two, the brain stays in a perfect state of active ready-to-go balance!

---

## 🔄 3. Antisymmetric Networks (The Game of Tag)

What happens when a Gas Cell (A) and a Brake Cell (B) are connected in a loop?
*   **Rule 1**: A excites B ($A \rightarrow B$ is positive).
*   **Rule 2**: B inhibits A ($B \rightarrow A$ is negative). This opposite relationship is called **Antisymmetric**.

Let's play it out like a game of tag:
1.  **A wakes up** (Gas!).
2.  **A excites B** (B wakes up!).
3.  **B inhibits A** ("Hey A, shut down!" $\rightarrow$ A goes to sleep).
4.  Since A is asleep, **A stops exciting B** (B goes to sleep).
5.  Since B is asleep, **B stops braking A** (A can wake up again!).
6.  **Repeat!**

This circle creates a perfect oscillation (a rhythmic wave of activity)!

---

## 💻 Try it Out!

Run the Python code in `example-codes/week-7/excitatory_inhibitory.py` to see a simulated Gas-and-Brake network oscillate back and forth in a beautiful wave!
