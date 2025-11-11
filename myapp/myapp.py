#!/usr/bin/env python3
import tkinter as tk
from tkinter import colorchooser

class Paint:
    def __init__(self, root):
        self.root = root
        self.root.title("Paint")
        self.root.geometry("650x500")
        
        self.color = "black"
        self.last_x = 0
        self.last_y = 0
        
        self.create_widgets()
        
        self.setup_drawing()
    
    def create_widgets(self):
        tool_frame = tk.Frame(self.root, bg='lightgray')
        tool_frame.pack(fill=tk.X, padx=5, pady=5)
        
        colors = ['black', 'red', 'green', 'blue', 'yellow', 'pink', 'purple']
        for color in colors:
            btn = tk.Button(tool_frame, bg=color, width=3, height=1,
                          command=lambda c=color: self.set_color(c))
            btn.pack(side=tk.LEFT, padx=2)
        
        color_btn = tk.Button(tool_frame, text='Другой цвет', 
                             command=self.choose_color)
        color_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = tk.Button(tool_frame, text='Очистить всё', 
                             command=self.clear_canvas, bg='white')
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        self.color_label = tk.Label(tool_frame, text='Цвет: ●', 
                                   fg=self.color, font=('Arial', 12))
        self.color_label.pack(side=tk.LEFT, padx=10)
    
    def setup_drawing(self):
        self.canvas = tk.Canvas(self.root, bg='white', 
                               width=580, height=400)
        self.canvas.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        self.canvas.bind('<B1-Motion>', self.paint)
        self.canvas.bind('<Button-1>', self.save_position)
        
        info_label = tk.Label(self.root, text='Рисуйте левой кнопкой мыши', 
                             fg='gray')
        info_label.pack(pady=5)
    
    def set_color(self, new_color):
        self.color = new_color
        self.color_label.config(fg=self.color)
    
    def choose_color(self):
        color = colorchooser.askcolor()[1]
        if color:
            self.color = color
            self.color_label.config(fg=self.color)
    
    def save_position(self, event):
        self.last_x = event.x
        self.last_y = event.y
    
    def paint(self, event):
        x, y = event.x, event.y
        self.canvas.create_line(self.last_x, self.last_y, x, y, 
                               fill=self.color, width=3, capstyle=tk.ROUND)
        self.last_x = x
        self.last_y = y
    
    def clear_canvas(self):
        self.canvas.delete("all")

if __name__ == "__main__":
    root = tk.Tk()
    app = Paint(root)
    root.mainloop()