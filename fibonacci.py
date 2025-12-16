import tkinter as tk

def fibonacci():
    n = int(entry.get())
    a, b = 0, 1
    result = ""

    for i in range(n):
        result += str(a) + " "
        a, b = b, a + b

    output_label.config(text=result)

def clear():
    entry.delete(0, tk.END)
    output_label.config(text="")

def exit_app():
    window.destroy()

# Create window
window = tk.Tk()
window.title("Fibonacci Series Generator")
window.geometry("420x320")
window.configure(bg="#E6F2FF")   # Background color

# Heading
tk.Label(
    window,
    text="Fibonacci Series Generator",
    font=("Arial", 16, "bold"),
    bg="#E6F2FF"
).pack(pady=15)

# Input label
tk.Label(
    window,
    text="Enter number of terms:",
    bg="#E6F2FF",
    font=("Arial", 11)
).pack()

# Entry box
entry = tk.Entry(window, font=("Arial", 11))
entry.pack(pady=5)

# Buttons frame
button_frame = tk.Frame(window, bg="#E6F2FF")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Generate",
    command=fibonacci,
    width=10,
    bg="#4CAF50",
    fg="white"
).grid(row=0, column=0, padx=8)

tk.Button(
    button_frame,
    text="Clear",
    command=clear,
    width=10,
    bg="#F44336",
    fg="white"
).grid(row=0, column=1, padx=8)

tk.Button(
    button_frame,
    text="Exit",
    command=exit_app,
    width=10,
    bg="#607D8B",
    fg="white"
).grid(row=0, column=2, padx=8)

# Output label
output_label = tk.Label(
    window,
    text="",
    bg="#E6F2FF",
    wraplength=380,
    font=("Arial", 11)
)
output_label.pack(pady=15)

# Run GUI
window.mainloop()
