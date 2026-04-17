import tkinter as tk
import random

# -----------------------------
# INITIAL TRAFFIC STATE
# -----------------------------
traffic = {
    "North": random.randint(10, 30),
    "South": random.randint(10, 30),
    "East": random.randint(10, 30),
    "West": random.randint(10, 30)
}

current_green = None
cycle = 0

# -----------------------------
# AI DECISION (Greedy Search)
# -----------------------------
def select_signal(traffic):
    # Heuristic: highest vehicle density
    return max(traffic, key=traffic.get)

# -----------------------------
# UPDATE TRAFFIC STATE
# -----------------------------
def update_traffic(selected):
    global traffic

    # Vehicles passing through green signal
    passed = random.randint(5, 12)
    traffic[selected] = max(0, traffic[selected] - passed)

    # Other directions accumulate vehicles
    for d in traffic:
        if d != selected:
            traffic[d] += random.randint(2, 6)

    return passed

# -----------------------------
# DRAW INTERSECTION
# -----------------------------
def draw_intersection():
    canvas.delete("all")

    # Draw roads
    canvas.create_rectangle(150, 0, 250, 400, fill="gray")
    canvas.create_rectangle(0, 150, 400, 250, fill="gray")

    # Draw signals (circles)
    draw_signal(200, 50, "North")
    draw_signal(200, 350, "South")
    draw_signal(50, 200, "West")
    draw_signal(350, 200, "East")

def draw_signal(x, y, direction):
    color = "green" if direction == current_green else "red"
    canvas.create_oval(x-20, y-20, x+20, y+20, fill=color)

    # Show vehicle count
    canvas.create_text(x, y+35, text=f"{direction}\n{traffic[direction]}", font=("Arial", 10), fill="black")

# -----------------------------
# MAIN SIMULATION LOOP
# -----------------------------
def run_simulation():
    global current_green, cycle

    cycle += 1

    # AI selects best lane
    selected = select_signal(traffic)
    current_green = selected

    # Update traffic
    passed = update_traffic(selected)

    # Update labels
    info_label.config(
        text=f"Cycle: {cycle} | GREEN: {selected} | Vehicles Passed: {passed}"
    )

    draw_intersection()

    # Repeat every 2 seconds
    root.after(2000, run_simulation)

# -----------------------------
# GUI SETUP
# -----------------------------
root = tk.Tk()
root.title("Smart Traffic Signal Control using AI")

canvas = tk.Canvas(root, width=400, height=400, bg="white")
canvas.pack()

info_label = tk.Label(root, text="Starting Simulation...", font=("Arial", 12))
info_label.pack(pady=10)

start_button = tk.Button(root, text="Start Simulation", command=run_simulation)
start_button.pack(pady=5)

draw_intersection()

root.mainloop()