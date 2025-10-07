from modules.editor import CodeEditor
from modules.ai_assistant import AIAssistant
from modules.project_viewer import ProjectViewer

class AppManager:
    def __init__(self):
        print("🔧 Inicializando Lumen IDE...")
        self.modules = {}

    def register_module(self, name, module_instance):
        self.modules[name] = module_instance
        print(f"✅ Módulo '{name}' registrado.")

    def start_all(self):
        for name, module in self.modules.items():
            if hasattr(module, "start"):
                module.start()
                print(f"🚀 Módulo '{name}' iniciado.")

    def stop_all(self):
        for name, module in self.modules.items():
            if hasattr(module, "stop"):
                module.stop()
                print(f"🛑 Módulo '{name}' encerrado.")

if __name__ == "__main__":
    app = AppManager()
    app.register_module("editor", CodeEditor())
    app.register_module("visualizer", ClassRelationView())
    app.register_module("terminal", TerminalWidget())


    app.start_all()
