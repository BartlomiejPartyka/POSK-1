import tkinter as tk
from tkinter import messagebox
import math


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x550")
        self.root.resizable(False, False)

        self.expression = ""

        # Display field
        self.display = tk.Entry(root, font=('Arial', 20),
                                borderwidth=5, justify='right')
        self.display.grid(row=0, column=0, columnspan=4,
                          padx=10, pady=20, ipady=10)

        # Keyboard bindings - bind to root window
        root.bind('<Key>', self.key_press)
        root.bind('<Return>', lambda e: self.calculate())
        root.bind('<Escape>', lambda e: self.clear())
        root.bind('<BackSpace>', lambda e: self.delete_last())

        # Button definitions
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
            ('C', 5, 0), ('√', 5, 1), ('^', 5, 2), ('←', 5, 3)
        ]

        # Creating buttons
        for (text, row, col) in buttons:
            if text == '=':
                button = tk.Button(root, text=text, font=('Arial', 18),
                                   width=5, height=2, bg='#4CAF50', fg='white',
                                   command=self.calculate)
            elif text == 'C':
                button = tk.Button(root, text=text, font=('Arial', 18),
                                   width=5, height=2, bg='#f44336', fg='white',
                                   command=self.clear)
            elif text == '←':
                button = tk.Button(root, text=text, font=('Arial', 18),
                                   width=5, height=2, bg='#FF9800', fg='white',
                                   command=self.delete_last)
            elif text == '√':
                button = tk.Button(root, text=text, font=('Arial', 18),
                                   width=5, height=2, bg='#2196F3', fg='white',
                                   command=self.square_root)
            elif text in ['/', '*', '-', '+', '^']:
                button = tk.Button(root, text=text, font=('Arial', 18),
                                   width=5, height=2, bg='#9E9E9E', fg='white',
                                   command=lambda t=text: self.add_char(t))
            else:
                button = tk.Button(root, text=text, font=('Arial', 18),
                                   width=5, height=2,
                                   command=lambda t=text: self.add_char(t))

            button.grid(row=row, column=col, padx=5, pady=5)

    def key_press(self, event):
        """Handle keyboard input"""
        key = event.char

        # Numbers and operators
        if key in '0123456789.+-*/^':
            self.add_char(key)
        # c to clear
        elif key.lower() == 'c':
            self.clear()
        # r or s for square root
        elif key.lower() in ['r', 's']:
            self.square_root()
        # Prevent default Entry behavior
        return 'break'

    def add_char(self, char):
        self.expression += str(char)
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)

    def clear(self):
        self.expression = ""
        self.display.delete(0, tk.END)

    def delete_last(self):
        self.expression = self.expression[:-1]
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)

    def square_root(self):
        try:
            if self.expression:
                result = math.sqrt(eval(self.expression))
                self.display.delete(0, tk.END)
                self.display.insert(0, str(result))
                self.expression = str(result)
            else:
                messagebox.showerror("Error", "No value to calculate square root")
        except Exception as e:
            messagebox.showerror("Error", f"Invalid expression: {e}")
            self.clear()

    def calculate(self):
        try:
            # Replace ^ with ** for exponentiation
            expression_to_eval = self.expression.replace('^', '**')
            result = eval(expression_to_eval)
            self.display.delete(0, tk.END)
            self.display.insert(0, str(result))
            self.expression = str(result)
        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero")
            self.clear()
        except Exception as e:
            messagebox.showerror("Error", f"Invalid expression: {e}")
            self.clear()
