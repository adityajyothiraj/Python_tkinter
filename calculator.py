import tkinter as tk

# Function to handle button clicks
def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + str(value))

# Function to evaluate expression
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# Function to clear display
def clear():
    entry.delete(0, tk.END)

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("320x450")
root.resizable(False, False)

# Display
entry = tk.Entry(
    root,
    font=("Arial", 24),
    bd=10,
    relief=tk.RIDGE,
    justify="right"
)
entry.pack(fill="both", padx=10, pady=10)

# Frame for buttons
frame = tk.Frame(root)
frame.pack()

# Button layout
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]

# Create buttons
for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")

    for btn in row:
        if btn == "=":
            command = calculate
        else:
            command = lambda x=btn: click(x)

        tk.Button(
            row_frame,
            text=btn,
            font=("Arial", 18),
            width=5,
            height=2,
            command=command
        ).pack(side="left", expand=True, fill="both")

# Clear button
tk.Button(
    root,
    text="C",
    font=("Arial", 18),
    bg="lightcoral",
    command=clear
).pack(fill="both", padx=10, pady=10)

root.mainloop()