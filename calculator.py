#python calculator
import tkinter as tk

#create app window
window = tk.Tk()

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
def update_display(value):
    global expression

    expression += str(value)

    display.delete(0, tk.END)
    display.insert(tk.END, expression)

#function to calculate results
def calculate():
    global expression

    try:
        result = str(eval(expression))

        display.delete(0, tk.END)
        display.insert(tk.END, result)

        expression = result

    except ZeroDivisionError:
        display.delete(0, tk.END)
        display.insert(tk.END, 'Devide by zero')
        expression = ""

    except Exception:
        display.delete(0, tk.END)
        display.insert(tk.END, 'Invalid calculation')
        expression = ''

#Function to clear calculator
def clear():
    global expression

    expression = "" 
    display.delete(0, tk.END)

#function to delete last character
def delete():
    global expression

    expression = expression[:-1]

    display.delete(0, tk.END)
    display.insert(tk.END, expression)

#create buttons
buttons = [
    ['AC', 'DEL', '%', '/'],
    ['7', '8', '9', '*'],
    ['4', '5', '6', '-'],
    ['1', '2', '3', '+'],
    ['0', '.', '=']
]

#Create frame to hold buttons
button_frame = tk.Frame(window)
button_frame.pack(expand=True, fill='both', padx=10, pady=10)

# loop throught button row
for row_index, row in enumerate(buttons):

    # loop through each button
    for column_index, button_text in enumerate(row):

        #creat function for each button
        if button_text == 'AC':
            command = clear

        elif button_text == 'DEL':
            command = delete

        elif button_text == '=':
            command = calculate

        else:
            command = lambda value=button_text: update_display(value)

        #create functional button
        button = tk.Button(
            button_frame,
            text=button_text,
            font=('Arial', 18, 'bold'),
            command=command,
            bg='#303641',
            fg='white',
            activebackground='#505968',
            activeforeground='white'
        )

        button.grid(
            row = row_index,
            column = column_index,
            sticky = 'nsew',
            padx = 4,
            pady = 4
        )
for i in range(5):
    button_frame.columnconfigure(i, weight = 1)

for i in range(4):
    button_frame.columnconfigure(i, weight = 1)

window.mainloop() 

