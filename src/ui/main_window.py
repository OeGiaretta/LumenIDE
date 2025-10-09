import tkinter as tk
from tkinter import ttk
from ui.theme_manager import ThemeManager
from editor.code_editor import CodeEditor
from terminal.terminal_widget import TerminalWidget
from visualizer.class_relation_view import ClassRelationView

class MainWindow:
    def __init__(self, master, config):
        self.master = master
        self.config = config
        self.master.title("LumenIDE")
        self.theme_manager = ThemeManager(self, master, config)

        # Gerenciamento de temas
        self.theme_manager = ThemeManager(self.master, self.config)
        self.theme_manager.apply_theme()

        self .create_menu()
        self.create_layouts()

        def create_menu(self):
            menubar = tk.Menu(self.master)

            # Menu Arquivo
            file_menu = tk.Menu(menubar, tearoff=0)
            file_menu.add_command(label="Novo", command=self.new_file)
            file_menu.add_command(label="Abrir", command=self.open_file)
            file_menu.add_command(label="Salvar", command=self.save_file)
            file_menu.add_separator()
            file_menu.add_command(label="Sair", command=self.master.quit)
            menubar.add_cascade(label="Arquivo", menu=file_menu)

            # Menu Editar
            edit_menu = tk.Menu(menubar, tearoff=0)
            edit_menu.add_command(label="Desfazer", command=self.undo)
            edit_menu.add_command(label="Refazer", command=self.redo)
            edit_menu.add_command(label="Editar", menu=edit_menu)

            # Menu Visualizar
            view_menu = tk.Menu(menubar, tearoff=0)
            view_menu.add_command(label="Tema Dark/Light", command=self.theme_manager.toggle_theme)
            menubar.add_cascade(label="Visualizar", menu=view_menu)

            # Menu Extensões
            extensions_menu = tk.Menu(menubar, tearoff=0)
            extensions_menu.add_command(label="Gerenciar Extensões", command=self.manage_extensions)
            menubar.add_cascade(label="Extensões", menu=extensions_menu)

            # Menu Ajuda
            help_menu = tk.Menu(menubar, tearoff=0)
            help_menu.add_command(label="Sobre", command=self.show_about)
            menubar.add_cascade(label="Ajuda", menu=help_menu)

            self.master.config(menu=menubar)

    def create_layouts(self):
        # Frames Principais
        self.left_frame = ttk.Frame(self.master, width=300)
        self.left_frame.pack(side=tk.LEFT, fill=tk.Y)

        self.right_frame = tk.Frame(self.master)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Editor de Código
        self.code_editor = CodeEditor(self.right_frame, font=self.config.editor_font)
        self.code_editor.pack(fill=tk.BOTH, expand=True)

        # Terminal na parte inferior
        self.terminal = TerminalWidget(self.master)
        self.terminal.pack(side=tk.BOTTOM, fill=tk.X)

        # Visualizador de Relações de Classes
        self.visualizer = ClassRelationView(self.left_frame)
        self.visualizer.pack(fill=tk.BOTH, expand=True)           