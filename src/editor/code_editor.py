import tkinter as tk

class CodeEditor(tk.Text):
    def __init__(self, master, config):
        super().__init__(
            master, 
            font=config.editor_font, 
            bg="#1e1e1e", 
            fg="#ffffff", 
            insertbackground="white"
        )