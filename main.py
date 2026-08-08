import tkinter as tk
from tkinter import ttk
from methods import bisection, newton, regula_falsi
from utils import create_function

# Solve function
def solve():
    for row in tree.get_children():
        tree.delete(row)

    expr = entry_func.get()
    f = create_function(expr)
    method = method_var.get()

    try:
        if method == "Bisection":
            a = float(entry_a.get())
            b = float(entry_b.get())
            root, steps = bisection(f, a, b)

        elif method == "Regula Falsi":
            a = float(entry_a.get())
            b = float(entry_b.get())
            root, steps = regula_falsi(f, a, b)

        else:  # Newton
            x0 = float(entry_guess.get())
            root, steps = newton(f, x0)

        if root is None:
            result_label.config(text="Invalid Input", fg="red")
            return

        for step in steps:
            tree.insert("", "end", values=(step[0], round(step[1], 6)))

        result_label.config(text=f"Root: {round(root,6)}", fg="lightgreen")

    except:
        result_label.config(text="Error!", fg="red")


# 🔥 NEW FUNCTION (IMPORTANT)
def update_inputs(*args):
    method = method_var.get()

    if method == "Newton":
        entry_a.config(state="disabled")
        entry_b.config(state="disabled")
        entry_guess.config(state="normal")
    else:
        entry_a.config(state="normal")
        entry_b.config(state="normal")
        entry_guess.config(state="disabled")


# Window
root = tk.Tk()
root.title("Root Finding Calculator")
root.geometry("500x600")
root.configure(bg="#1e1e1e")

# Style
style = ttk.Style()
style.theme_use("default")

style.configure("Treeview",
    background="#2d2d2d",
    foreground="white",
    rowheight=25,
    fieldbackground="#2d2d2d"
)

style.configure("Treeview.Heading",
    background="#007acc",
    foreground="white",
    font=("Arial", 10, "bold")
)

# Title
tk.Label(root, text="Root Finding Calculator",
         font=("Arial", 18, "bold"),
         bg="#1e1e1e", fg="white").pack(pady=15)

# Function input
entry_func = tk.Entry(root, font=("Arial", 12), width=30, justify="center")
entry_func.insert(0, "x**3 - x - 2")
entry_func.pack(pady=10)

# Method selection
method_var = tk.StringVar(value="Bisection")
method_menu = tk.OptionMenu(root, method_var, "Bisection", "Regula Falsi", "Newton")
method_menu.pack(pady=10)

# 🔥 TRACE METHOD CHANGE
method_var.trace("w", update_inputs)

# Inputs
entry_a = tk.Entry(root, font=("Arial", 12), justify="center")
entry_a.insert(0, "a")
entry_a.pack(pady=5)

entry_b = tk.Entry(root, font=("Arial", 12), justify="center")
entry_b.insert(0, "b")
entry_b.pack(pady=5)

entry_guess = tk.Entry(root, font=("Arial", 12), justify="center")
entry_guess.insert(0, "Initial Guess")
entry_guess.pack(pady=5)

# Button
tk.Button(root, text="Solve",
          font=("Arial", 12, "bold"),
          bg="#007acc", fg="white",
          width=15,
          command=solve).pack(pady=20)

# Result
result_label = tk.Label(root, text="",
                        font=("Arial", 14),
                        bg="#1e1e1e")
result_label.pack(pady=10)

# Table
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(pady=10)

tree = ttk.Treeview(frame, columns=("Iteration", "Value"), show="headings", height=12)

tree.heading("Iteration", text="Iteration")
tree.heading("Value", text="Value of x")

tree.column("Iteration", width=100, anchor="center")
tree.column("Value", width=200, anchor="center")

tree.pack()

# 🔥 INITIAL STATE
update_inputs()

root.mainloop()
