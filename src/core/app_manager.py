import tkinter as tk
from ui.main_window import MainWindow
from settings.config_manager import ConfigManager

class AppManager:
    def __init__(self):
        self.config = ConfigManager()
        self.root = tk.Tk()
        self.main_window = MainWindow(self.root, self.config)

    def run(self):
        self.root.mainloop()