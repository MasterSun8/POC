from tkinter import *
from tkinter import ttk

import tkinter as tk

class App(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        self.frame = ttk.Frame(self, padding=50)
        self.frame.grid()

    def addButton(self, label, _command){
        
    }

    def addEntryWithLabel(self, labelText:Text, labelButton:Text, _column:int, _row:int, _command):
        label = ttk.Label(self.frame, text=labelText)
        label.grid(column=_column, row=_row)
        entry = ttk.Entry(self.frame)
        contents = tk.StringVar()
        entry["textvariable"] = contents
        entry.grid(column=_column+1, row=_row)
        printbutton = ttk.Button(self.frame, text=labelButton, command=lambda: _command(contents))
        printbutton.grid(column=_column+2, row=_row)
        return contents

    def print_contents(self, contents, contents2=None):
        print("Threshold:", contents.get())
        if contents2:
            print("Multiprogowanie:", contents2.get())