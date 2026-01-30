#!/usr/bin/env python3
"""
Advanced Calculator - The Most Comprehensive Calculator Ever
Features:
- Basic & Scientific Calculations
- Graphing & Plotting
- Statistical Analysis
- Matrix Operations
- Unit Conversions
- Number Base Conversions
- Expression History
- Memory Operations
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from scipy import stats
from datetime import datetime
import json
import os

class AdvancedCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Calculator - Ultra Premium Edition")
        self.root.geometry("1200x800")
        self.root.configure(bg="#1e1e1e")
        
        # Variables
        self.expression = tk.StringVar()
        self.result = tk.StringVar()
        self.history = []
        self.memory = 0
        self.graph_data = []
        
        # Theme colors
        self.bg_color = "#1e1e1e"
        self.fg_color = "#ffffff"
        self.button_color = "#0d47a1"
        self.button_hover = "#1565c0"
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create tabs
        self.basic_frame = ttk.Frame(self.notebook, style="Dark.TFrame")
        self.scientific_frame = ttk.Frame(self.notebook, style="Dark.TFrame")
        self.graphing_frame = ttk.Frame(self.notebook, style="Dark.TFrame")
        self.conversion_frame = ttk.Frame(self.notebook, style="Dark.TFrame")
        self.statistics_frame = ttk.Frame(self.notebook, style="Dark.TFrame")
        self.matrix_frame = ttk.Frame(self.notebook, style="Dark.TFrame")
        
        self.notebook.add(self.basic_frame, text="Basic")
        self.notebook.add(self.scientific_frame, text="Scientific")
        self.notebook.add(self.graphing_frame, text="Graphing")
        self.notebook.add(self.conversion_frame, text="Convert")
        self.notebook.add(self.statistics_frame, text="Statistics")
        self.notebook.add(self.matrix_frame, text="Matrix")
        
        # Build each tab
        self.build_basic_tab()
        self.build_scientific_tab()
        self.build_graphing_tab()
        self.build_conversion_tab()
        self.build_statistics_tab()
        self.build_matrix_tab()
        
        # Configure styles
        self.configure_styles()
    
    def configure_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Dark.TFrame", background="#1e1e1e")
        style.configure("Dark.TLabel", background="#1e1e1e", foreground="#ffffff")
        style.configure("Dark.TButton", background="#0d47a1", foreground="#ffffff")
        
    def build_basic_tab(self):
        """Build the basic calculator tab"""
        # Display frame
        display_frame = tk.Frame(self.basic_frame, bg="#1e1e1e")
        display_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Expression display
        expr_label = tk.Label(display_frame, text="Expression:", bg="#1e1e1e", fg="#ffffff")
        expr_label.pack(anchor=tk.W)
        
        expr_entry = tk.Entry(display_frame, textvariable=self.expression, 
                              font=("Arial", 14), bg="#2e2e2e", fg="#ffffff",
                              insertbackground="white")
        expr_entry.pack(fill=tk.X, pady=5)
        
        # Result display
        result_label = tk.Label(display_frame, text="Result:", bg="#1e1e1e", fg="#ffffff")
        result_label.pack(anchor=tk.W)
        
        result_entry = tk.Entry(display_frame, textvariable=self.result,
                                font=("Arial", 14, "bold"), bg="#2e2e2e", 
                                fg="#00ff00", insertbackground="white")
        result_entry.pack(fill=tk.X, pady=5)
        
        # Button frame
        button_frame = tk.Frame(self.basic_frame, bg="#1e1e1e")
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Button layout
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
            ["Clear", "Backspace", "√", "%"]
        ]
        
        for row in buttons:
            row_frame = tk.Frame(button_frame, bg="#1e1e1e")
            row_frame.pack(fill=tk.BOTH, expand=True, pady=5)
            
            for btn_text in row:
                btn = tk.Button(row_frame, text=btn_text, font=("Arial", 14, "bold"),
                               bg="#0d47a1", fg="#ffffff", activebackground="#1565c0",
                               command=lambda x=btn_text: self.on_button_click(x))
                btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # Memory and History frame
        control_frame = tk.Frame(self.basic_frame, bg="#1e1e1e")
        control_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Button(control_frame, text=f"Memory: {self.memory}", font=("Arial", 10),
                 bg="#0d47a1", fg="#ffffff", command=self.show_memory_menu).pack(side=tk.LEFT, padx=5)
        tk.Button(control_frame, text="History", font=("Arial", 10),
                 bg="#0d47a1", fg="#ffffff", command=self.show_history).pack(side=tk.LEFT, padx=5)
    
    def build_scientific_tab(self):
        """Build scientific calculator tab"""
        display_frame = tk.Frame(self.scientific_frame, bg="#1e1e1e")
        display_frame.pack(fill=tk.X, padx=10, pady=10)
        
        expr_entry = tk.Entry(display_frame, textvariable=self.expression,
                              font=("Arial", 14), bg="#2e2e2e", fg="#ffffff",
                              insertbackground="white")
        expr_entry.pack(fill=tk.X, pady=5)
        
        result_entry = tk.Entry(display_frame, textvariable=self.result,
                                font=("Arial", 14, "bold"), bg="#2e2e2e",
                                fg="#00ff00", insertbackground="white")
        result_entry.pack(fill=tk.X, pady=5)
        
        button_frame = tk.Frame(self.scientific_frame, bg="#1e1e1e")
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scientific_buttons = [
            ["sin", "cos", "tan", "π"],
            ["log", "ln", "e^x", "x²"],
            ["√x", "x³", "1/x", "!"],
            ["sinh", "cosh", "tanh", "deg→rad"],
            ["asin", "acos", "atan", "rad→deg"],
            ["Clear", "=", "Backspace", "Ans"]
        ]
        
        for row in scientific_buttons:
            row_frame = tk.Frame(button_frame, bg="#1e1e1e")
            row_frame.pack(fill=tk.BOTH, expand=True, pady=5)
            
            for btn_text in row:
                btn = tk.Button(row_frame, text=btn_text, font=("Arial", 10, "bold"),
                               bg="#0d47a1", fg="#ffffff", activebackground="#1565c0",
                               command=lambda x=btn_text: self.scientific_operation(x))
                btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
    
    def build_graphing_tab(self):
        """Build graphing tab"""
        control_frame = tk.Frame(self.graphing_frame, bg="#1e1e1e")
        control_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(control_frame, text="Function:", bg="#1e1e1e", fg="#ffffff").pack(side=tk.LEFT, padx=5)
        self.func_entry = tk.Entry(control_frame, font=("Arial", 12), bg="#2e2e2e", 
                                    fg="#ffffff", insertbackground="white", width=40)
        self.func_entry.pack(side=tk.LEFT, padx=5)
        self.func_entry.insert(0, "sin(x)")
        
        tk.Button(control_frame, text="Plot", font=("Arial", 10),
                 bg="#0d47a1", fg="#ffffff", command=self.plot_function).pack(side=tk.LEFT, padx=5)
        
        self.canvas_frame = tk.Frame(self.graphing_frame, bg="#1e1e1e")
        self.canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def build_conversion_tab(self):
        """Build unit conversion tab"""
        frame = tk.Frame(self.conversion_frame, bg="#1e1e1e")
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        conversions = [
            ("Length (km to miles)", lambda x: x * 0.621371),
            ("Temperature (C to F)", lambda x: x * 9/5 + 32),
            ("Weight (kg to lbs)", lambda x: x * 2.20462),
            ("Volume (L to gallons)", lambda x: x * 0.264172),
            ("Energy (J to cal)", lambda x: x * 0.239006),
            ("Speed (m/s to mph)", lambda x: x * 2.23694),
        ]
        
        for conv_name, conv_func in conversions:
            conv_frame = tk.Frame(frame, bg="#2e2e2e", relief=tk.RIDGE, bd=1)
            conv_frame.pack(fill=tk.X, pady=10)
            
            tk.Label(conv_frame, text=conv_name, bg="#2e2e2e", fg="#ffffff", 
                    font=("Arial", 11, "bold")).pack(anchor=tk.W, padx=10, pady=5)
            
            input_frame = tk.Frame(conv_frame, bg="#2e2e2e")
            input_frame.pack(fill=tk.X, padx=10, pady=5)
            
            input_entry = tk.Entry(input_frame, font=("Arial", 10), bg="#1e1e1e", 
                                   fg="#ffffff", insertbackground="white")
            input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
            
            output_label = tk.Label(input_frame, text="", bg="#2e2e2e", fg="#00ff00", 
                                   font=("Arial", 10, "bold"))
            output_label.pack(side=tk.LEFT, padx=5)
            
            def convert_value(entry=input_entry, func=conv_func, output=output_label):
                try:
                    val = float(entry.get())
                    result = func(val)
                    output.config(text=f"{result:.4f}")
                except:
                    output.config(text="Invalid")
            
            tk.Button(input_frame, text="Convert", font=("Arial", 10),
                     bg="#0d47a1", fg="#ffffff", 
                     command=convert_value).pack(side=tk.LEFT, padx=5)
    
    def build_statistics_tab(self):
        """Build statistics tab"""
        frame = tk.Frame(self.statistics_frame, bg="#1e1e1e")
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Label(frame, text="Enter Numbers (comma-separated):", bg="#1e1e1e", 
                fg="#ffffff", font=("Arial", 11)).pack(anchor=tk.W, pady=5)
        
        self.stats_entry = tk.Entry(frame, font=("Arial", 12), bg="#2e2e2e", 
                                    fg="#ffffff", insertbackground="white")
        self.stats_entry.pack(fill=tk.X, pady=5)
        
        button_frame = tk.Frame(frame, bg="#1e1e1e")
        button_frame.pack(fill=tk.X, pady=10)
        
        stats_funcs = [
            ("Mean", self.calc_mean),
            ("Median", self.calc_median),
            ("Std Dev", self.calc_std),
            ("Sum", self.calc_sum),
            ("Min/Max", self.calc_min_max),
            ("Variance", self.calc_variance)
        ]
        
        for name, func in stats_funcs:
            tk.Button(button_frame, text=name, font=("Arial", 10),
                     bg="#0d47a1", fg="#ffffff",
                     command=func).pack(side=tk.LEFT, padx=5, fill=tk.BOTH, expand=True)
        
        self.stats_result = tk.Text(frame, font=("Arial", 11), bg="#2e2e2e",
                                    fg="#00ff00", height=10, width=50)
        self.stats_result.pack(fill=tk.BOTH, expand=True, pady=10)
    
    def build_matrix_tab(self):
        """Build matrix operations tab"""
        frame = tk.Frame(self.matrix_frame, bg="#1e1e1e")
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Matrix A
        tk.Label(frame, text="Matrix A (rows; cols separated by space):", 
                bg="#1e1e1e", fg="#ffffff", font=("Arial", 11)).pack(anchor=tk.W, pady=5)
        
        self.matrix_a = tk.Text(frame, font=("Arial", 10), bg="#2e2e2e",
                                fg="#ffffff", height=5, width=50)
        self.matrix_a.pack(fill=tk.BOTH, expand=True, pady=5)
        self.matrix_a.insert(1.0, "1 2\n3 4")
        
        # Matrix B
        tk.Label(frame, text="Matrix B (rows; cols separated by space):", 
                bg="#1e1e1e", fg="#ffffff", font=("Arial", 11)).pack(anchor=tk.W, pady=5)
        
        self.matrix_b = tk.Text(frame, font=("Arial", 10), bg="#2e2e2e",
                                fg="#ffffff", height=5, width=50)
        self.matrix_b.pack(fill=tk.BOTH, expand=True, pady=5)
        self.matrix_b.insert(1.0, "1 0\n0 1")
        
        # Operations
        ops_frame = tk.Frame(frame, bg="#1e1e1e")
        ops_frame.pack(fill=tk.X, pady=10)
        
        matrix_ops = [
            ("A + B", self.matrix_add),
            ("A - B", self.matrix_sub),
            ("A × B", self.matrix_mult),
            ("Det A", self.matrix_det),
            ("Inv A", self.matrix_inv),
            ("Transpose", self.matrix_transpose)
        ]
        
        for name, func in matrix_ops:
            tk.Button(ops_frame, text=name, font=("Arial", 10),
                     bg="#0d47a1", fg="#ffffff",
                     command=func).pack(side=tk.LEFT, padx=5, fill=tk.BOTH, expand=True)
        
        self.matrix_result = tk.Text(frame, font=("Arial", 10), bg="#2e2e2e",
                                     fg="#00ff00", height=8, width=50)
        self.matrix_result.pack(fill=tk.BOTH, expand=True, pady=10)
    
    def on_button_click(self, char):
        """Handle button clicks in basic calculator"""
        current = self.expression.get()
        
        if char == "=":
            try:
                ans = eval(current)
                self.result.set(f"{ans}")
                self.history.append(f"{current} = {ans}")
            except:
                self.result.set("Error")
        elif char == "Clear":
            self.expression.set("")
            self.result.set("")
        elif char == "Backspace":
            self.expression.set(current[:-1])
        elif char == "√":
            self.expression.set(current + "**0.5")
        elif char == "%":
            try:
                ans = eval(current) / 100
                self.result.set(f"{ans}")
            except:
                self.result.set("Error")
        else:
            self.expression.set(current + char)
    
    def scientific_operation(self, op):
        """Handle scientific operations"""
        current = self.expression.get()
        
        if op == "sin":
            self.expression.set(current + "sin(")
        elif op == "cos":
            self.expression.set(current + "cos(")
        elif op == "tan":
            self.expression.set(current + "tan(")
        elif op == "log":
            self.expression.set(current + "log10(")
        elif op == "ln":
            self.expression.set(current + "log(")
        elif op == "π":
            self.expression.set(current + str(math.pi))
        elif op == "e^x":
            self.expression.set(current + "exp(")
        elif op == "x²":
            self.expression.set(current + "**2")
        elif op == "√x":
            self.expression.set(current + "sqrt(")
        elif op == "x³":
            self.expression.set(current + "**3")
        elif op == "1/x":
            self.expression.set(current + "1/(")
        elif op == "!":
            try:
                ans = math.factorial(int(eval(current)))
                self.result.set(f"{ans}")
            except:
                self.result.set("Error")
        elif op == "sinh":
            self.expression.set(current + "sinh(")
        elif op == "cosh":
            self.expression.set(current + "cosh(")
        elif op == "tanh":
            self.expression.set(current + "tanh(")
        elif op == "asin":
            self.expression.set(current + "asin(")
        elif op == "acos":
            self.expression.set(current + "acos(")
        elif op == "atan":
            self.expression.set(current + "atan(")
        elif op == "deg→rad":
            try:
                ans = math.radians(float(eval(current)))
                self.result.set(f"{ans}")
            except:
                self.result.set("Error")
        elif op == "rad→deg":
            try:
                ans = math.degrees(float(eval(current)))
                self.result.set(f"{ans}")
            except:
                self.result.set("Error")
        elif op == "=":
            try:
                expr = current.replace("sin", "math.sin").replace("cos", "math.cos")\
                              .replace("tan", "math.tan").replace("log10", "math.log10")\
                              .replace("log", "math.log").replace("sqrt", "math.sqrt")\
                              .replace("exp", "math.exp").replace("sinh", "math.sinh")\
                              .replace("cosh", "math.cosh").replace("tanh", "math.tanh")\
                              .replace("asin", "math.asin").replace("acos", "math.acos")\
                              .replace("atan", "math.atan")
                ans = eval(expr)
                self.result.set(f"{ans}")
                self.history.append(f"{current} = {ans}")
            except:
                self.result.set("Error")
        elif op == "Clear":
            self.expression.set("")
            self.result.set("")
        elif op == "Backspace":
            self.expression.set(current[:-1])
        elif op == "Ans":
            try:
                self.expression.set(current + self.result.get())
            except:
                pass
    
    def plot_function(self):
        """Plot a function"""
        try:
            func_str = self.func_entry.get()
            x = np.linspace(-2*np.pi, 2*np.pi, 1000)
            y = eval(func_str.replace('x', 'np.array(x)'))
            
            # Clear previous plots
            for widget in self.canvas_frame.winfo_children():
                widget.destroy()
            
            fig = Figure(figsize=(8, 6), dpi=100, facecolor="#2e2e2e")
            ax = fig.add_subplot(111, facecolor="#1e1e1e")
            ax.plot(x, y, color="#00ff00", linewidth=2)
            ax.grid(True, alpha=0.3, color="#666666")
            ax.set_xlabel("x", color="#ffffff")
            ax.set_ylabel("y", color="#ffffff")
            ax.set_title(f"Graph of {func_str}", color="#ffffff")
            ax.tick_params(colors="#ffffff")
            
            canvas = FigureCanvasTkAgg(fig, master=self.canvas_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        except Exception as e:
            messagebox.showerror("Error", f"Invalid function: {str(e)}")
    
    def calc_mean(self):
        """Calculate mean"""
        try:
            data = [float(x.strip()) for x in self.stats_entry.get().split(',')]
            mean = np.mean(data)
            self.stats_result.delete(1.0, tk.END)
            self.stats_result.insert(1.0, f"Mean: {mean:.6f}")
        except:
            self.stats_result.delete(1.0, tk.END)
            self.stats_result.insert(1.0, "Error: Invalid input")
    
    def calc_median(self):
        """Calculate median"""
        try:
            data = [float(x.strip()) for x in self.stats_entry.get().split(',')]
            median = np.median(data)
            self.stats_result.delete(1.0, tk.END)
            self.stats_result.insert(1.0, f"Median: {median:.6f}")
        except:
            self.stats_result.delete(1.0, tk.END)
            self.stats_result.insert(1.0, "Error: Invalid input")
    
    def calc_std(self):
        """Calculate standard deviation"""
        try:
            data = [float(x.strip()) for x in self.stats_entry.get().split(',')]
            std = np.std(data)
            self.stats_result.delete(1.0, tk.END)
            self.stats_result.insert(1.0, f"Std Dev: {std:.6f}")
        except:
            self.stats_result.delete(1.0, tk.END)
            self.stats_result.insert(1.0, "Error: Invalid input")
    
    def calc_sum(self):
        """Calculate sum"""
        try:
            data = [float(x.strip()) for x in self.stats_entry.get().split(',')]
            total = np.sum(data)
            self.stats_result.delete(1.0, tk.END)
            self.stats_result.insert(1.0, f"Sum: {total:.6f}")
        except:
            self.stats_result.delete(1.0, tk.END)
            self.stats_result.insert(1.0, "Error: Invalid input")
    
    def calc_min_max(self):
        """Calculate min and max"""
        try:
            data = [float(x.strip()) for x in self.stats_entry.get().split(',')]
            self.stats_result.delete(1.0, tk.END)
            self.stats_result.insert(1.0, f"Min: {min(data):.6f}\nMax: {max(data):.6f}")
        except:
            self.stats_result.delete(1.0, tk.END)
            self.stats_result.insert(1.0, "Error: Invalid input")
    
    def calc_variance(self):
        """Calculate variance"""
        try:
            data = [float(x.strip()) for x in self.stats_entry.get().split(',')]
            var = np.var(data)
            self.stats_result.delete(1.0, tk.END)
            self.stats_result.insert(1.0, f"Variance: {var:.6f}")
        except:
            self.stats_result.delete(1.0, tk.END)
            self.stats_result.insert(1.0, "Error: Invalid input")
    
    def matrix_add(self):
        """Matrix addition"""
        try:
            a = self.parse_matrix(self.matrix_a.get(1.0, tk.END))
            b = self.parse_matrix(self.matrix_b.get(1.0, tk.END))
            result = np.array(a) + np.array(b)
            self.display_matrix_result(result)
        except:
            self.matrix_result.delete(1.0, tk.END)
            self.matrix_result.insert(1.0, "Error in matrix addition")
    
    def matrix_sub(self):
        """Matrix subtraction"""
        try:
            a = self.parse_matrix(self.matrix_a.get(1.0, tk.END))
            b = self.parse_matrix(self.matrix_b.get(1.0, tk.END))
            result = np.array(a) - np.array(b)
            self.display_matrix_result(result)
        except:
            self.matrix_result.delete(1.0, tk.END)
            self.matrix_result.insert(1.0, "Error in matrix subtraction")
    
    def matrix_mult(self):
        """Matrix multiplication"""
        try:
            a = self.parse_matrix(self.matrix_a.get(1.0, tk.END))
            b = self.parse_matrix(self.matrix_b.get(1.0, tk.END))
            result = np.dot(a, b)
            self.display_matrix_result(result)
        except:
            self.matrix_result.delete(1.0, tk.END)
            self.matrix_result.insert(1.0, "Error in matrix multiplication")
    
    def matrix_det(self):
        """Matrix determinant"""
        try:
            a = self.parse_matrix(self.matrix_a.get(1.0, tk.END))
            det = np.linalg.det(a)
            self.matrix_result.delete(1.0, tk.END)
            self.matrix_result.insert(1.0, f"Det(A) = {det:.6f}")
        except:
            self.matrix_result.delete(1.0, tk.END)
            self.matrix_result.insert(1.0, "Error calculating determinant")
    
    def matrix_inv(self):
        """Matrix inverse"""
        try:
            a = self.parse_matrix(self.matrix_a.get(1.0, tk.END))
            inv = np.linalg.inv(a)
            self.display_matrix_result(inv)
        except:
            self.matrix_result.delete(1.0, tk.END)
            self.matrix_result.insert(1.0, "Error: Matrix not invertible")
    
    def matrix_transpose(self):
        """Matrix transpose"""
        try:
            a = self.parse_matrix(self.matrix_a.get(1.0, tk.END))
            trans = np.array(a).T
            self.display_matrix_result(trans)
        except:
            self.matrix_result.delete(1.0, tk.END)
            self.matrix_result.insert(1.0, "Error in transpose")
    
    def parse_matrix(self, text):
        """Parse matrix from text"""
        rows = []
        for line in text.strip().split('\n'):
            if line.strip():
                rows.append([float(x) for x in line.split()])
        return rows
    
    def display_matrix_result(self, matrix):
        """Display matrix result"""
        self.matrix_result.delete(1.0, tk.END)
        result_str = ""
        for row in matrix:
            result_str += "  ".join(f"{x:.4f}" for x in row) + "\n"
        self.matrix_result.insert(1.0, result_str)
    
    def show_memory_menu(self):
        """Show memory operations menu"""
        try:
            current = float(self.result.get())
            menu = tk.Toplevel(self.root)
            menu.title("Memory Operations")
            menu.geometry("300x200")
            menu.configure(bg="#1e1e1e")
            
            tk.Label(menu, text=f"Memory: {self.memory}", bg="#1e1e1e", fg="#ffffff",
                    font=("Arial", 12)).pack(pady=10)
            
            tk.Button(menu, text="M+ (Add to Memory)", bg="#0d47a1", fg="#ffffff",
                     command=lambda: self.memory_add(current)).pack(pady=5, fill=tk.X, padx=10)
            tk.Button(menu, text="M- (Subtract from Memory)", bg="#0d47a1", fg="#ffffff",
                     command=lambda: self.memory_sub(current)).pack(pady=5, fill=tk.X, padx=10)
            tk.Button(menu, text="MR (Recall Memory)", bg="#0d47a1", fg="#ffffff",
                     command=self.memory_recall).pack(pady=5, fill=tk.X, padx=10)
            tk.Button(menu, text="MC (Clear Memory)", bg="#0d47a1", fg="#ffffff",
                     command=self.memory_clear).pack(pady=5, fill=tk.X, padx=10)
        except:
            messagebox.showwarning("Warning", "No value to store in memory")
    
    def memory_add(self, val):
        """Add to memory"""
        self.memory += val
        messagebox.showinfo("Memory", f"Added {val}. Memory = {self.memory}")
    
    def memory_sub(self, val):
        """Subtract from memory"""
        self.memory -= val
        messagebox.showinfo("Memory", f"Subtracted {val}. Memory = {self.memory}")
    
    def memory_recall(self):
        """Recall memory"""
        self.result.set(str(self.memory))
    
    def memory_clear(self):
        """Clear memory"""
        self.memory = 0
        messagebox.showinfo("Memory", "Memory cleared")
    
    def show_history(self):
        """Show calculation history"""
        if not self.history:
            messagebox.showinfo("History", "No history yet")
            return
        
        history_window = tk.Toplevel(self.root)
        history_window.title("Calculation History")
        history_window.geometry("400x400")
        history_window.configure(bg="#1e1e1e")
        
        text = tk.Text(history_window, bg="#2e2e2e", fg="#00ff00", font=("Arial", 10))
        text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        for item in self.history:
            text.insert(tk.END, item + "\n")
        
        text.config(state=tk.DISABLED)


if __name__ == "__main__":
    root = tk.Tk()
    calc = AdvancedCalculator(root)
    root.mainloop()
