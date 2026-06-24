import customtkinter as ctk


class MemoryWindow(ctk.CTkToplevel):

    def __init__(self, parent, memory_manager):

        super().__init__(parent)

        self.memory_manager = memory_manager


        self.title("Память ARIS")
        self.geometry("600x400")


        self.box = ctk.CTkTextbox(
            self,
            font=("Segoe UI", 15)
        )

        self.box.pack(
            expand=True,
            fill="both",
            padx=10,
            pady=10
        )


        self.load_memory()



    def load_memory(self):

        memories = self.memory_manager.get_context()


        self.box.insert(
            "end",
            memories
        )