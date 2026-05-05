from tkinter import *
from tkinter import ttk

import tkinter as tk

class App(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        self.frame = ttk.Frame(self, padding=50)
        self.frame.grid()

    def addLabel(self, label, _column, _row):
        label = ttk.Label(self.frame, text=label)
        label.grid(column=_column, row=_row)
        return label

    def addButton(self, label, labelButton, _column, _row, _command):
        if label is not None:
            self.addLabel(label, _column, _row)
            _column += 1
        button = ttk.Button(self.frame, text=labelButton, command=_command)
        button.grid(column=_column, row=_row)
        return button

    def addEntry(self, label:Text, labelButton:Text, _column:int, _row:int, _command):
        if label is not None:
            self.addLabel(label, _column, _row)
            _column += 1
        entry = ttk.Entry(self.frame)
        contents = tk.StringVar()
        entry["textvariable"] = contents
        entry.grid(column=_column, row=_row)
        _column += 1
        button = ttk.Button(self.frame, text=labelButton, command=lambda: _command(contents))
        button.grid(column=_column, row=_row)
        return contents
    
    def addDropdown(self, label:Text, options:list, _column:int, _row:int, _command):
        if label is not None:
            self.addLabel(label, _column, _row)
            _column += 1
        variable = tk.StringVar()
        dropdown = ttk.OptionMenu(self.frame, variable, options[0], *options, command=lambda _: _command(variable))
        dropdown.grid(column=_column, row=_row)
        return variable