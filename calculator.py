#python calculator
import tkinter as tk

#create app window
window = tk.TK()

window.title("Python Calculator")

window.geometry("350x500")

window.resizable(False, False)

#store the current calculation
expression = ""

#create the display
display = tk.Entry(
    window, 
    font = ('Arial', 28),
    justify = 'right',
    borderwidth = 10
)

#position display
display.pack(fill = 'both', padx=10, pady=20, ipady=15)

#function for updated display