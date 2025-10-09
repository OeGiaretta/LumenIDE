import tkinter as tk

class ClassRelationView(tk.Text):
    def __init__(self, master):
        super().__init__(master, bg="#2e2e2e", fg="#ffffff")
        self.insert(tk.END, "Class Relation View Initialized...\n")
        self.config(state=tk.DISABLED)