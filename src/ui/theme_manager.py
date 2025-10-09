class ThemeManager:
    def __init__(self, master, config):
        self.master = master
        self.config = config
        
    def apply_theme(self):
        if self.config.theme == "dark":
            bg = "#1e1e1e"
            fg = "#ffffff"
        else:
            bg = "#ffffff"
            fg = "#000000"
        self.master.configure(bg=bg)

class SomeOtherClass:
    def __init__(self, master, config):
        self.master = master
        self.config = config
        self.theme_manager = ThemeManager(self.master, self.config)
