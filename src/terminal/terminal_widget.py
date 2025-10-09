import tkinter as tk

class TerminalWidget(tk.Text):
    def __init__(self, master):
        super().__init__(
            master, 
            height=10, 
            bg="black", 
            fg="green", 
            insertbackground="white"
        )
        self.insert(tk.END, "Terminal Initialized...\n")
        self.config(state=tk.DISABLED)