import tkinter as tk
from tkinter import messagebox

def calculate_backup():
    try:
        voltage = float(voltage_entry.get())
        capacity = float(capacity_entry.get())
        load = float(load_entry.get())
        efficiency = float(efficiency_entry.get())

        battery_energy = voltage * capacity
        usable_energy = battery_energy * (efficiency / 100)

        backup_hours = usable_energy / load

        hours = int(backup_hours)
        minutes = int((backup_hours - hours) * 60)

        result_label.config(
            text=f"Battery Energy: {battery_energy:.0f} Wh\n"
                 f"Usable Energy: {usable_energy:.0f} Wh\n"
                 f"Backup Time: {hours} hr {minutes} min"
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter valid numbers."
        )

# Main Window
root = tk.Tk()
root.title("Battery Backup Calculator")
root.geometry("450x500")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="Battery Backup Calculator",
    font=("Arial", 18, "bold")
)
title.pack(pady=15)

# Voltage
tk.Label(
    root,
    text="Battery Voltage (V)",
    font=("Arial", 12)
).pack()

voltage_entry = tk.Entry(root, font=("Arial", 12))
voltage_entry.pack(pady=5)

# Capacity
tk.Label(
    root,
    text="Battery Capacity (Ah)",
    font=("Arial", 12)
).pack()

capacity_entry = tk.Entry(root, font=("Arial", 12))
capacity_entry.pack(pady=5)

# Load
tk.Label(
    root,
    text="Load Power (W)",
    font=("Arial", 12)
).pack()

load_entry = tk.Entry(root, font=("Arial", 12))
load_entry.pack(pady=5)

# Efficiency
tk.Label(
    root,
    text="Inverter Efficiency (%)",
    font=("Arial", 12)
).pack()

efficiency_entry = tk.Entry(root, font=("Arial", 12))
efficiency_entry.insert(0, "85")
efficiency_entry.pack(pady=5)

# Button
tk.Button(
    root,
    text="Calculate",
    font=("Arial", 12),
    command=calculate_backup
).pack(pady=15)

# Result
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14)
)
result_label.pack(pady=20)

root.mainloop()