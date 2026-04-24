import tkinter as tk

def click(button_text):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(button_text))


def clear():
    entry.delete(0, tk.END)


def calculate():
    try:
        expression = entry.get()
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except ZeroDivisionError:
        entry.delete(0, tk.END)
        entry.insert(0, "Error: ÷0")
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


# Create window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

# Entry field
entry = tk.Entry(root, font=("Arial", 20), bd=10, relief=tk.RIDGE, justify="right")
entry.pack(fill=tk.BOTH, ipadx=8, pady=10)

# Buttons layout
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+'],
]

frame = tk.Frame(root)
frame.pack()

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")

    for btn in row:
        if btn == "=":
            action = calculate
        else:
            action = lambda x=btn: click(x)

        tk.Button(row_frame, text=btn, font=("Arial", 16),
                  command=action).pack(side="left", expand=True, fill="both")

# Clear button
tk.Button(root, text="C", font=("Arial", 16), command=clear).pack(fill="both")

root.mainloop()