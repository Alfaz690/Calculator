import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.configure(bg="black")
root.resizable(False, True)

entry = tk.Entry(
    root,
    font=("Segoe UI", 20),
    bg="dark grey",
    fg="white",
    bd=0,
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipady=10)

def press(v):
    entry.insert(tk.END, v)

def clear():
    entry.delete(0, tk.END)

def calc():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "error")


buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row_val = 1
col_val = 0

for button in buttons:
    tk.Button(root, text=button, font=("Segoe UI", 15), bg="grey", fg="white", bd=0, command=lambda b=button: press(b) if b != '=' else calc()).grid(row=row_val, column=col_val, padx=5, pady=5, ipadx=10, ipady=10)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

tk.Button(root, text='C', font=("Segoe UI", 15), bg="red", fg="white", bd=0, command=clear).grid(row=row_val, column=0, columnspan=4, padx=5, pady=5, ipadx=10, ipady=10)
    