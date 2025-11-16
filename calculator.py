import tkinter as tk
from tkinter import messagebox
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")
        
        # Variables
        self.equation = ""
        self.result_var = tk.StringVar()
        
        # Create UI
        self.create_display()
        self.create_buttons()
    
    def create_display(self):
        # Display frame
        display_frame = tk.Frame(self.root, bg="#1e1e1e")
        display_frame.pack(expand=True, fill="both", padx=10, pady=10)
        
        # Result display
        display = tk.Entry(
            display_frame,
            textvariable=self.result_var,
            font=("Arial", 28, "bold"),
            bg="#2d2d2d",
            fg="#ffffff",
            bd=0,
            justify="right",
            state="readonly"
        )
        display.pack(expand=True, fill="both", ipady=20)
    
    def create_buttons(self):
        # Button frame
        button_frame = tk.Frame(self.root, bg="#1e1e1e")
        button_frame.pack(expand=True, fill="both", padx=10, pady=10)
        
        # Button layout
        buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['√', '0', '.', '=']
        ]
        
        # Colors
        number_color = "#3a3a3a"
        operator_color = "#ff9500"
        special_color = "#505050"
        equals_color = "#34c759"
        
        for i, row in enumerate(buttons):
            for j, button_text in enumerate(row):
                # Determine button color
                if button_text in ['C', '⌫', '%', '√']:
                    bg_color = special_color
                elif button_text in ['/', '*', '-', '+']:
                    bg_color = operator_color
                elif button_text == '=':
                    bg_color = equals_color
                else:
                    bg_color = number_color
                
                button = tk.Button(
                    button_frame,
                    text=button_text,
                    font=("Arial", 20, "bold"),
                    bg=bg_color,
                    fg="#ffffff",
                    bd=0,
                    command=lambda x=button_text: self.on_button_click(x),
                    activebackground=bg_color,
                    activeforeground="#ffffff",
                    cursor="hand2"
                )
                button.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
        
        # Configure grid weights for responsive buttons
        for i in range(5):
            button_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            button_frame.grid_columnconfigure(j, weight=1)
    
    def on_button_click(self, value):
        if value == 'C':
            self.clear()
        elif value == '⌫':
            self.backspace()
        elif value == '=':
            self.calculate()
        elif value == '√':
            self.square_root()
        elif value == '%':
            self.percentage()
        else:
            self.append_to_equation(value)
    
    def append_to_equation(self, value):
        self.equation += str(value)
        self.result_var.set(self.equation)
    
    def clear(self):
        self.equation = ""
        self.result_var.set("")
    
    def backspace(self):
        self.equation = self.equation[:-1]
        self.result_var.set(self.equation)
    
    def calculate(self):
        try:
            # Replace common symbols
            equation = self.equation.replace('×', '*').replace('÷', '/')
            result = eval(equation)
            
            # Format result
            if isinstance(result, float):
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 10)
            
            self.result_var.set(str(result))
            self.equation = str(result)
        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero!")
            self.clear()
        except Exception as e:
            messagebox.showerror("Error", "Invalid expression!")
            self.clear()
    
    def square_root(self):
        try:
            if self.equation:
                result = math.sqrt(float(self.equation))
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 10)
                self.result_var.set(str(result))
                self.equation = str(result)
        except ValueError:
            messagebox.showerror("Error", "Cannot calculate square root of negative number!")
            self.clear()
        except Exception as e:
            messagebox.showerror("Error", "Invalid input for square root!")
            self.clear()
    
    def percentage(self):
        try:
            if self.equation:
                result = float(self.equation) / 100
                self.result_var.set(str(result))
                self.equation = str(result)
        except Exception as e:
            messagebox.showerror("Error", "Invalid input for percentage!")
            self.clear()

def main():
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()