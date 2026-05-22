import customtkinter as ctk

# Theme settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Main window
root = ctk.CTk()
root.title("Modern Calculator")
root.geometry("320x500")

expression = ""

# Display
display = ctk.CTkEntry(
    root,
    width=300,
    height=60,
    font=("Arial", 24),
    justify="right"
)

display.pack(pady=20)


# Button click function
def click(value):
    global expression

    expression += str(value)

    display.delete(0, "end")
    display.insert(0, expression)


# Calculate function
def calculate():
    global expression

    try:
        result = str(eval(expression))

        display.delete(0, "end")
        display.insert(0, result)

        expression = result

    except:
        display.delete(0, "end")
        display.insert(0, "Error")

        expression = ""


# Clear function
def clear():
    global expression

    expression = ""

    display.delete(0, "end")


# Buttons layout
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]

# Create buttons
for row in buttons:

    frame = ctk.CTkFrame(root)
    frame.pack(pady=5)

    for button in row:

        if button == "=":
            command = calculate
        else:
            command = lambda x=button: click(x)

        btn = ctk.CTkButton(
            frame,
            text=button,
            width=60,
            height=60,
            font=("Arial", 20),
            command=command
        )

        btn.pack(side="left", padx=5)


# Clear button
clear_btn = ctk.CTkButton(
    root,
    text="CLEAR",
    height=50,
    fg_color="red",
    command=clear
)

clear_btn.pack(pady=20, fill="x", padx=20)

# Run app
root.mainloop()