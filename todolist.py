import tkinter as tk
from tkinter import messagebox
import os

TASK_FILE = "tasks.txt"

# -----------------------
# Functions
# -----------------------

def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as file:
            for task in file.readlines():
                task_listbox.insert(tk.END, task.strip())

def save_tasks():
    tasks = task_listbox.get(0, tk.END)
    with open(TASK_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def add_task():
    task = task_entry.get().strip()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task.")
        return

    task_listbox.insert(tk.END, task)
    task_entry.delete(0, tk.END)
    save_tasks()

def delete_task():
    try:
        selected = task_listbox.curselection()[0]
        task_listbox.delete(selected)
        save_tasks()
    except:
        messagebox.showwarning(
            "Warning",
            "Please select a task to delete."
        )

def mark_completed():
    try:
        selected = task_listbox.curselection()[0]
        task = task_listbox.get(selected)

        if not task.startswith("✔ "):
            task_listbox.delete(selected)
            task_listbox.insert(selected, "✔ " + task)

        save_tasks()

    except:
        messagebox.showwarning(
            "Warning",
            "Please select a task."
        )

# -----------------------
# Main Window
# -----------------------

root = tk.Tk()
root.title("To-Do List")
root.geometry("450x550")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="My To-Do List",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

# Task Entry
task_entry = tk.Entry(
    root,
    font=("Arial", 14)
)
task_entry.pack(fill="x", padx=20, pady=10)

# Add Button
add_btn = tk.Button(
    root,
    text="Add Task",
    font=("Arial", 12),
    command=add_task
)
add_btn.pack(pady=5)

# Listbox Frame
frame = tk.Frame(root)
frame.pack(fill="both", expand=True, padx=20, pady=10)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

task_listbox = tk.Listbox(
    frame,
    font=("Arial", 14),
    selectmode=tk.SINGLE,
    yscrollcommand=scrollbar.set
)

task_listbox.pack(
    side=tk.LEFT,
    fill=tk.BOTH,
    expand=True
)

scrollbar.config(command=task_listbox.yview)

# Buttons Frame
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

complete_btn = tk.Button(
    btn_frame,
    text="Mark Completed",
    width=15,
    command=mark_completed
)
complete_btn.grid(row=0, column=0, padx=5)

delete_btn = tk.Button(
    btn_frame,
    text="Delete Task",
    width=15,
    command=delete_task
)
delete_btn.grid(row=0, column=1, padx=5)

# Load Saved Tasks
load_tasks()

# Run App
root.mainloop()