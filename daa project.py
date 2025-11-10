import tkinter as tk
from tkinter import messagebox
import random
import heapq
import numpy as np
import matplotlib.pyplot as plt

# ---------------- GLOBAL DATA STRUCTURES ---------------- #
# Using a priority queue (min-heap) for better scheduling efficiency
landing_queue = []
takeoff_queue = []

# ---------------- FUNCTIONS ---------------- #
def add_flight():
    """Add a random flight with priority to landing or takeoff queue."""
    flight_id = f"FL-{random.randint(100, 999)}"
    action = random.choice(["Landing", "Takeoff"])
    priority = random.randint(1, 10)  # Lower value = higher urgency

    if action == "Landing":
        heapq.heappush(landing_queue, (priority, flight_id))
    else:
        heapq.heappush(takeoff_queue, (priority, flight_id))
    
    update_display()

def manage_runway():
    """Allow the most urgent flight to use the runway (Greedy Choice)."""
    if landing_queue:
        priority, current = heapq.heappop(landing_queue)
        messagebox.showinfo("Runway Update", f"✈️ Flight {current} (Priority {priority}) has LANDED safely.")
    elif takeoff_queue:
        priority, current = heapq.heappop(takeoff_queue)
        messagebox.showinfo("Runway Update", f"🛫 Flight {current} (Priority {priority}) has TAKEN OFF successfully.")
    else:
        messagebox.showinfo("Runway Idle", "No flights waiting.")
    update_display()

def show_stats():
    """Display traffic stats using matplotlib (simulation)."""
    times = np.arange(1, 11)
    landings = np.random.randint(1, 10, size=10)
    takeoffs = np.random.randint(1, 10, size=10)

    plt.plot(times, landings, marker='o', label='Landings')
    plt.plot(times, takeoffs, marker='x', label='Takeoffs')
    plt.title("Air Traffic Flow Over Time")
    plt.xlabel("Time (minutes)")
    plt.ylabel("Number of Flights")
    plt.legend()
    plt.grid(True)
    plt.show()

def clear_queues():
    """Clear both landing and takeoff queues."""
    landing_queue.clear()
    takeoff_queue.clear()
    update_display()

def update_display():
    """Update the queues on the screen."""
    landing_list.delete(0, tk.END)
    takeoff_list.delete(0, tk.END)

    for p, f in sorted(landing_queue):
        landing_list.insert(tk.END, f"{f} (P={p})")
    for p, f in sorted(takeoff_queue):
        takeoff_list.insert(tk.END, f"{f} (P={p})")
    
    total_label.config(text=f"Total Flights: {len(landing_queue) + len(takeoff_queue)}")

# ---------------- TKINTER GUI DESIGN ---------------- #
root = tk.Tk()
root.title("🛫 Air Traffic Control System (Priority Queue Based)")
root.geometry("700x520")
root.config(bg="#e3f2fd")

# Title
tk.Label(root, text="AIR TRAFFIC CONTROL SYSTEM (Greedy + Priority Queue)",
         font=("Arial", 16, "bold"), bg="#2196f3", fg="white", pady=10).pack(fill=tk.X)

# Frame for queues
frame = tk.Frame(root, bg="#e3f2fd")
frame.pack(pady=20)

tk.Label(frame, text="Landing Queue (Higher Priority)", font=("Arial", 12, "bold"), bg="#e3f2fd").grid(row=0, column=0, padx=40)
tk.Label(frame, text="Takeoff Queue", font=("Arial", 12, "bold"), bg="#e3f2fd").grid(row=0, column=1, padx=40)

landing_list = tk.Listbox(frame, width=30, height=10, font=("Courier", 11))
takeoff_list = tk.Listbox(frame, width=30, height=10, font=("Courier", 11))
landing_list.grid(row=1, column=0, padx=40)
takeoff_list.grid(row=1, column=1, padx=40)

# Total count label
total_label = tk.Label(root, text="Total Flights: 0", font=("Arial", 11, "italic"), bg="#e3f2fd")
total_label.pack(pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#e3f2fd")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add Flight", command=add_flight, bg="#64b5f6", width=15).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="Manage Runway", command=manage_runway, bg="#81c784", width=15).grid(row=0, column=1, padx=10)
tk.Button(btn_frame, text="Show Stats", command=show_stats, bg="#ba68c8", width=15).grid(row=0, column=2, padx=10)
tk.Button(btn_frame, text="Clear All", command=clear_queues, bg="#ef5350", width=15).grid(row=0, column=3, padx=10)

# Footer
tk.Label(root, text="Developed by Nidhi | Tkinter + Heap (Priority Queue) + Greedy Algorithm",
         bg="#e3f2fd", fg="#0d47a1", font=("Arial", 9)).pack(side="bottom", pady=10)

root.mainloop()
