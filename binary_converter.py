import tkinter as tk
from tkinter import messagebox


# Create the main window
window = tk.Tk()
window.title("Binary Builder & Converter")


# Variables for the displayed values
bits_var = tk.StringVar(value="")
decimal_var = tk.StringVar(value="0")
hex_var = tk.StringVar(value="0")


# Add a 0 or 1 to the current bits
def add_bit(bit):
    bits_var.set(bits_var.get() + bit)


# Remove the last bit
def backspace():
    bits = bits_var.get()

    if bits:
        bits_var.set(bits[:-1])


# Clear all values
def clear():
    bits_var.set("")
    decimal_var.set("0")
    hex_var.set("0")


# Convert binary to decimal and hexadecimal
def convert():
    bits = bits_var.get().strip()

    if not bits:
        messagebox.showwarning(
            "Empty Input",
            "Enter at least one bit before converting."
        )
        return

    decimal_value = int(bits, 2)

    decimal_var.set(str(decimal_value))
    hex_var.set(format(decimal_value, "X"))


# Labels
tk.Label(window, text="Current Bits:").grid(
    row=0, column=0, sticky="w", padx=10, pady=15
)

tk.Label(window, text="Decimal:").grid(
    row=1, column=0, sticky="w", padx=10, pady=10
)

tk.Label(window, text="Hex:").grid(
    row=2, column=0, sticky="w", padx=10, pady=10
)


# Value displays
tk.Label(window, textvariable=bits_var).grid(
    row=0, column=2, sticky="e", padx=10
)

tk.Label(window, textvariable=decimal_var).grid(
    row=1, column=2, sticky="e", padx=10
)

tk.Label(window, textvariable=hex_var).grid(
    row=2, column=2, sticky="e", padx=10
)


# 0 button
tk.Button(
    window,
    text="0",
    command=lambda: add_bit("0"),
    width=15,
    height=4
).grid(row=3, column=0, padx=5, pady=5)


# 1 button
tk.Button(
    window,
    text="1",
    command=lambda: add_bit("1"),
    width=15,
    height=4
).grid(row=3, column=1, padx=5, pady=5)


# Convert button
tk.Button(
    window,
    text="Convert",
    command=convert,
    width=15,
    height=4
).grid(row=3, column=2, padx=5, pady=5)


# Backspace button
tk.Button(
    window,
    text="Backspace",
    command=backspace,
    width=15,
    height=4
).grid(row=4, column=0, padx=5, pady=5)


# Clear button
tk.Button(
    window,
    text="Clear",
    command=clear,
    width=15,
    height=4
).grid(row=4, column=1, padx=5, pady=5)


# Start the GUI
window.mainloop()