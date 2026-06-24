import threading
import customtkinter as ctk

from core.database import Database
from core.ollama_client import OllamaClient

from memory.analyzer import MemoryAnalyzer
from memory.memory_manager import MemoryManager

from commands.system_commands import SystemCommands
from commands.command_manager import CommandManager
from commands.file_commands import FileCommands
from commands.system_info import SystemInfo
from commands.process_monitor import ProcessMonitor
from commands.web_commands import WebCommands
from core.memory_manager import MemoryManager
from core.memory_analyzer import MemoryAnalyzer
from config.settings import ARIS_NAME
from gui.memory_window import MemoryWindow
from commands.alias_commands import AliasCommands
from commands.media_scanner import MediaScanner
from commands.file_indexer import FileIndexer
from commands.library_commands import LibraryCommands

from commands.program_commands import ProgramCommands

class ChatWindow(ctk.CTk):

    def __init__(self):

        super().__init__()


        self.db = Database()
        self.ai = OllamaClient()
        self.memory_manager = MemoryManager(self.db)
        self.memory_analyzer = MemoryAnalyzer(self.ai)
        self.system = SystemCommands()
        self.files = FileCommands()
        self.programs = ProgramCommands()
        self.pending_action = None
        self.last_file_results = []
        self.media = MediaScanner(
            self.db
        )
        self.sysinfo = SystemInfo()
        self.monitor = ProcessMonitor()
        self.web = WebCommands()
        self.aliases = AliasCommands(
            self.db
        )
        self.file_indexer = FileIndexer(
            self.db
        )
        self.libraries = LibraryCommands(
            self.db
        )
        self.command_manager = CommandManager(
            self.ai,
            self.system
        )

        self.memory_manager = MemoryManager(self.db)
        self.memory_analyzer = MemoryAnalyzer(self.ai)


        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")


        self.title(ARIS_NAME)
        self.geometry("1100x750")


        self.memory_visible = False


        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)



        # ===== Верхняя панель =====


        self.header = ctk.CTkFrame(
            self,
            height=70
        )

        self.header.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=15,
            pady=15
        )


        self.header.grid_columnconfigure(
            0,
            weight=1
        )


        self.name_label = ctk.CTkLabel(
            self.header,
            text="ARIS Assistant",
            font=("Segoe UI", 26, "bold")
        )

        self.name_label.grid(
            row=0,
            column=0,
            padx=20
        )



        self.model_label = ctk.CTkLabel(
            self.header,
            text=f"Model: {self.ai.model}",
            font=("Segoe UI", 14)
        )

        self.model_label.grid(
            row=0,
            column=1,
            padx=20
        )



        self.memory_button = ctk.CTkButton(
            self.header,
            text="🧠 Память",
            width=120,
            command=self.toggle_memory
        )

        self.memory_button.grid(
            row=0,
            column=2,
            padx=10
        )


        self.commands_button = ctk.CTkButton(
            self.header,
            text="📖 Команды",
            width=120,
            command=self.toggle_commands
        )

        self.commands_button.grid(
            row=0,
            column=3,
            padx=10
        )




        # ===== Основная область =====


        self.main_frame = ctk.CTkFrame(
            self
        )

        self.main_frame.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=15
        )


        self.main_frame.grid_columnconfigure(
            0,
            weight=1
        )

        self.main_frame.grid_rowconfigure(
            0,
            weight=1
        )



        self.chat_box = ctk.CTkTextbox(
            self.main_frame,
            font=("Consolas",15),
            corner_radius=20,
            border_width=1
        )


        self.chat_box.grid(
            row=0,
            column=0,
            sticky="nsew"
        )




        # ===== Панель памяти =====


        self.memory_panel = ctk.CTkTextbox(
            self.main_frame,
            width=280,
            font=("Segoe UI",14)
        )

        self.commands_panel = ctk.CTkTextbox(
            self,
            width=350
        )

        self.commands_visible = False




        # ===== Нижняя часть =====


        self.bottom = ctk.CTkFrame(
            self
        )


        self.bottom.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=15,
            pady=15
        )


        self.bottom.grid_columnconfigure(
            0,
            weight=1
        )



        self.input_box = ctk.CTkEntry(
            self.bottom,
            height=45,
            font=("Segoe UI",16),
            placeholder_text="Введите сообщение..."
        )


        self.input_box.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=10
        )


        self.input_box.bind(
            "<Return>",
            self.enter_pressed
        )



        self.send_button = ctk.CTkButton(
            self.bottom,
            text="➤",
            width=70,
            height=45,
            command=self.send_message
        )

        self.send_button.grid(
            row=0,
            column=1
        )


        self.status = ctk.CTkLabel(
            self,
            text="ARIS готов"
        )


        self.status.grid(
            row=3,
            column=0,
            pady=5
        )



        self.load_history()



    def enter_pressed(self,event):

        self.send_message()

        return "break"



    def toggle_memory(self):

        if self.memory_visible:

            self.memory_panel.grid_forget()

            self.memory_visible = False


        else:

            self.memory_panel.grid(
                row=0,
                column=1,
                padx=15,
                sticky="ns"
            )


            self.show_memory()

            self.memory_visible = True



    def show_memory(self):

        self.memory_panel.delete(
            "1.0",
            "end"
        )


        self.memory_panel.insert(
            "end",
            "ARIS Memory\n\n"
        )


        memories = self.db.get_memories()


        if not memories:

            self.memory_panel.insert(
                "end",
                "Память пуста"
            )


        else:

            for item in memories:

                self.memory_panel.insert(
                    "end",
                    "• " + item[0] + "\n"
                )

            self.clear_memory_button = ctk.CTkButton(
                self.memory_panel.master,
                text="🗑 Очистить память",
                command=self.clear_memory
            )

    def clear_memory(self):

        self.db.cursor.execute(
            "DELETE FROM memories"
        )

        self.db.conn.commit()


        self.show_memory()



    def load_history(self):

        messages = self.db.get_last_messages(50)

        messages.reverse()


        for role, text in messages:


            if role == "user":

                self.chat_box.insert(
                    "end",
                    f"\n👤 Вы\n{text}\n"
                )


            else:

                self.chat_box.insert(
                    "end",
                    f"\n🤖 ARIS\n{text}\n"
                )

        self.chat_box.see("end")



    def send_message(self):

        text = self.input_box.get().strip()


        if not text:

            return


        self.input_box.delete(
            0,
            "end"
        )


        self.chat_box.insert(
            "end",
            f"\n👤 Вы\n{text}\n"
        )


        self.db.save_message(
            "user",
            text
        )


        self.status.configure(
            text="ARIS думает..."
        )


        threading.Thread(
            target=self.answer,
            args=(text,),
            daemon=True
        ).start()



    def answer(self, text):

        try:


        # ===== Команды компьютера =====


            #command_result = self.command_manager.execute(text)

            command_result = None


            low = text.lower()

            command_result = None

            command_text = low

            remove_words = [
                "пожалуйста открой",
                "можешь открыть",
                "хочу открыть",
                "хочу запустить",
                "мне нужен",
                "мне нужна",
                "мне надо",
                "открой мне",
                "запусти мне",
                "открой",
                "запусти"
            ]


            for word in remove_words:

                command_text = command_text.replace(
                    word,
                    ""
                )


            command_text = command_text.strip()

            if low == "да":

                if self.pending_action == "shutdown":

                    self.pending_action = None

                    command_result = (
                        self.system.shutdown_pc()
                    )


                elif self.pending_action == "restart":

                    self.pending_action = None

                    command_result = (
                        self.system.restart_pc()
                    )


                elif self.pending_action == "recycle":

                    self.pending_action = None

                    command_result = (
                        self.system.clear_recycle_bin()
                    )


            elif low == "нет":

                if self.pending_action:

                    self.pending_action = None

                    command_result = "Действие отменено"


            if low.startswith("запомни сериал"):

                alias = low.replace(
                    "запомни сериал",
                    ""
                ).strip()

                if not alias:

                    return "Укажи название"

                return self.aliases.add_series_alias(
                    alias
                )
            if low.startswith("запомни"):

                fact = text.replace(
                    "запомни",
                    ""
                ).strip()


                self.memory_manager.add_memory(
                    fact
                )


                return "Запомнил"

            if low == "что грузит компьютер":

                command_result = (
                    self.monitor.get_top_processes()
                )

            if low == "состояние компьютера":

                command_result = (
                    self.sysinfo.get_status()
                )


            elif low == "информация о системе":

                command_result = (
                    self.sysinfo.get_system_info()
                )

            elif (
                low == "полная информация о компьютере"
                or low == "характеристики компьютера"
            ):

                command_result = (
                    self.sysinfo.get_full_status()
                )

            elif (
                low == "очисти корзину"
                or low == "удали корзину"
            ):
        

                self.pending_action = "recycle"

                command_result = (
                    "В корзине будут удалены все файлы.\n\n"
                    "Продолжить?\n"
                    "Ответьте: да или нет"
                )


            elif low == "сделай скриншот":

                command_result = (
                    self.system.screenshot()
                )

            elif low == "сделай скрин":

                command_result = (
                    self.system.screenshot()
                )

            elif (
                low == "открой скриншоты"
                or low == "открой папку скриншотов"
            ):

                command_result = (
                    self.system.open_screenshots_folder()
                )

            elif (
                low == "открой скрины"
                or low == "открой папку скриншотов"
            ):

                command_result = (
                    self.system.open_screenshots_folder()
                )

            elif (
                low == "покажи последний скрин"
                or low == "открой последний скрин"
            ):

                command_result = (
                    self.system.open_last_screenshot()
                )

            elif (
                low == "заблокируй компьютер"
                or low == "заблокируй пк"
                or low == "заблокируй"
                ):

                command_result = (
                    self.system.lock_pc()
                )

            elif low == "выключи компьютер":

                self.pending_action = "shutdown"

                command_result = (
                    "Вы действительно хотите выключить компьютер?\n\n"
                    "Ответьте: да или нет"
                )

            elif low == "перезагрузи компьютер":

                self.pending_action = "restart"

                command_result = (
                    "Вы действительно хотите перезагрузить компьютер?\n\n"
                    "Ответьте: да или нет"
                )

            elif (
                low == "спящий режим"
                or low == "усыпи компьютер"
                ):

                command_result = (
                    self.system.sleep_pc()
                )

            elif low == "мои программы":

                command_result = (
                    self.programs.known_programs()
                )

            elif low.startswith("забудь программу"):

                name = low.replace(
                    "забудь программу",
                    ""
                ).strip()

                command_result = (
                    self.programs.forget_program(name)
                )

            elif low == "добавь библиотеку":

                command_result = (
                    self.libraries.add_library()
                )

            elif low == "мои библиотеки":

                libraries = self.db.get_libraries()

                if not libraries:

                    command_result = (
                        "Библиотеки не добавлены"
                    )

                else:

                    text_result = (
                        "Библиотеки:\n\n"
                    )

                    for i, item in enumerate(
                        libraries,
                        start=1
                    ):

                        text_result += (
                            f"{i}. {item[0]}\n"
                        )

                    command_result = text_result

            elif low.startswith(
                "открой библиотеку"
            ):

                try:

                    number = int(
                        low.replace(
                            "открой библиотеку",
                            ""
                        ).strip()
                    ) - 1

                    result = (
                        self.db.get_library_by_index(
                            number
                        )
                    )

                    if result:

                        import os

                        os.startfile(
                            result[1]
                        )

                        command_result = (
                            f"Открываю {result[0]}"
                        )

                    else:

                        command_result = (
                            "Библиотека не найдена"
                        )

                except:

                    command_result = (
                        "Укажи номер библиотеки"
                    )

            elif low == "обнови индекс файлов":

                command_result = (
                    self.file_indexer.build_index()
                )

            elif low == "обнови библиотеку сериалов":

                command_result = (
                    self.media.scan_series()
                )

            elif low == "покажи сериалы":

                series = self.db.get_series()


                if not series:

                    command_result = (
                        "Библиотека пуста"
                    )

                else:

                    text_result = (
                        "Сериалы:\n\n"
                    )


                    for i, item in enumerate(
                        series,
                        start=1
                    ):

                        text_result += (
                            f"{i}. {item[0]}\n"
                        )


                    command_result = text_result

            elif low.startswith("открой сериал"):

                number = low.replace(
                    "открой сериал",
                    ""
                ).strip()

                try:

                    index = int(number) - 1

                    result = self.db.get_series_by_index(
                        index
                    )

                    if result:

                        import os

                        os.startfile(
                            result[1]
                        )

                        command_result = (
                            f"Открываю {result[0]}"
                        )

                    else:

                        command_result = (
                    "Сериал не найден"
                        )

                except:

                    command_result = (
                        "Укажи номер сериала"
                    )

            elif low.startswith("открой сайт"):

                site_name = command_text.replace(
                    "сайт",
                    ""
                ).strip()


                web_result = self.web.open_site(
                    site_name
                )


                if web_result:

                    command_result = web_result

            elif low.startswith(
                "открой папку файла"
                ):

                try:

                    import os

                    number = int(
                        low.replace(
                            "открой папку файла",
                            ""
                        ).strip()
                    ) - 1

                    if (
                        number < 0
                        or number >= len(
                            self.last_file_results
                        )
                    ):

                        command_result = (
                            "Неверный номер"
                        )

                    else:

                        path = (
                            self.last_file_results[
                                number
                            ][1]
                        )

                        folder = os.path.dirname(
                            path
                        )

                        os.startfile(
                            folder
                        )

                        command_result = (
                            "Открываю папку"
                        )

                except:

                    command_result = (
                        "Укажи номер файла"
                    )


            elif low.startswith("открой папку"):

                name = text.replace(
                    "открой папку",
                    ""
                ).strip()

                command_result = self.files.open_folder(
                    name
                )

            elif low.startswith(
                "открой файл"
            ):

                try:

                    number = int(
                        low.replace(
                            "открой файл",
                            ""
                        ).strip()
                    ) - 1


                    if (
                        number < 0
                        or number >= len(
                            self.last_file_results
                        )
                    ):

                        command_result = (
                            "Неверный номер"
                        )

                    else:

                        import os

                        path = (
                            self.last_file_results[
                                number
                            ][1]
                        )

                        os.startfile(
                            path
                        )

                        command_result = (
                        "Открываю файл"
                        )

                except:

                    command_result = (
                        "Укажи номер файла"
                    )

            elif low.startswith("запомни сериал"):

                alias = low.replace(
                    "запомни сериал",
                    ""
                ).strip()

                if not alias:

                    command_result = (
                        "Укажи название"
                    )

                else:

                    command_result = (
                        self.aliases.add_series_alias(
                            alias
                        )
                    )

            elif low.startswith("открой"):

                name = low.replace(
                    "открой",
                    ""
                ).strip()


    # 1. Проверяем системные инструменты Windows

                windows_result = self.system.open_windows_tool(
                    name
                )


                if windows_result:

                    command_result = windows_result


                else:

        # 2. Проверяем стандартные папки

                    folder_result = self.system.open_windows_folder(
                        name
                    )


                    if folder_result:

                        command_result = folder_result


                    else:

            # 3. Проверяем сохранённые алиасы

                        alias_result = self.aliases.open_alias(
                            name
                        )


                        if alias_result:

                            command_result = alias_result


                        else:

                # 4. Проверяем программы

                            command_result = self.programs.open_program(
                                name
                            )

            elif low.startswith("закрой"):

                name = low.replace(
                    "закрой",
                    ""
                ).strip()

                command_result = (
                    self.programs.close_program(
                        name
                    )
                    )


            elif low.startswith(
                "найди файл"
            ):

                query = low.replace(
                    "найди файл",
                    ""
                ).strip()

                results = (
                    self.db.search_file_index(
                        query
                    )
                )

                self.last_file_results = results

                if not results:

                    command_result = (
                        "Ничего не найдено"
                    )

                else:

                    text_result = (
                        "Найдено:\n\n"
                    )

                    for i, item in enumerate(
                        results,
                        start=1
                    ):

                        text_result += (
                            f"{i}. {item[0]}\n"
                        )

                    command_result = text_result


            elif low.startswith("создай файл"):

                name = text.replace(
                    "создай файл",
                    ""
                ).strip()

                command_result = self.files.create_file(
                    name
                )

            elif low.startswith("создай папку"):

                name = text.replace(
                    "создай папку",
                    ""
                ).strip()

                command_result = self.files.create_folder(
                    name
                )


            elif low.startswith("удали файл"):

                name = text.replace(
                    "удали файл",
                    ""
                ).strip()

                command_result = self.files.delete_file(
                    name
                )

            elif low.startswith("перемести файл"):

                command = text.replace(
                    "перемести файл",
                    ""
                ).strip()


                parts = command.split(" в ")


                if len(parts) == 2:

                    command_result = self.files.move_file(
                        parts[0].strip(),
                        parts[1].strip()
                    )

                else:

                    command_result = (
                        "Используй: "
                        "перемести файл file.txt в папка"
                    )

            elif low.startswith("переименуй файл"):

                command = text.replace(
                    "переименуй файл",
                    ""
                ).strip()

                parts = command.split(" в ")

                if len(parts) == 2:

                    command_result = self.files.rename_file(
                        parts[0].strip(),
                        parts[1].strip()
                    )

                else:

                    command_result = (
                        "Используй: переименуй файл старое_имя в новое_имя"
                    )


            if command_result:

                answer = command_result

            else:

                result = self.memory_analyzer.analyze(
                    text
                )

                if result["save"]:

                    self.memory_manager.add_memory(
                        result["fact"]
                    )

                context = self.memory_manager.get_context()



                prompt = f"""

Ты ARIS, персональный помощник.

{context}

Пользователь:
{text}

Отвечай только на русском языке.

"""


                answer = self.ai.generate(
                    prompt
                )

                memory = self.memory_analyzer.analyze(
                    text
                )


                if memory["save"]:

                    self.memory_manager.add_memory(
                        memory["fact"]
                    )



            self.db.save_message(
                "assistant",
                answer
            )


            self.after(

                0,

                lambda:
                self.show_answer(answer)

            )



        except Exception as e:


            error_text = str(e)


            self.after(

                0,

                lambda:
                self.show_answer(
                    f"Ошибка: {error_text}"
                )

            )




    def show_answer(self,text):


        self.chat_box.insert(
            "end",
            f"\n🤖 ARIS\n{text}\n"
        )


        self.chat_box.see(
            "end"
        )


        self.status.configure(
            text="ARIS готов"
        )

    def open_memory(self):

        MemoryWindow(
            self,
            self.memory_manager
        )

    def toggle_commands(self):

        if self.commands_visible:

            self.commands_panel.grid_forget()

            self.commands_visible = False

        else:

            self.commands_panel.grid(
                row=0,
                column=1,
                rowspan=4,
                padx=15,
                sticky="ns"
            )

            self.show_commands()

            self.commands_visible = True

    def show_commands(self):

        self.commands_panel.delete(
            "1.0",
            "end"
        )

        self.commands_panel.insert(
            "end",
            """

        📖 Команды ARIS

        ПРОГРАММЫ

        открой телеграм
        открой стим
        открой ворд

        ФАЙЛЫ

        найди файл ...
        открой файл 1
        открой папку файла 1
        создай файл ...

        ПАПКИ

        открой папку ...
        добавь библиотеку
        мои библиотеки
        открой библиотеку 1

        СЕРИАЛЫ

        запомни сериал ...
        открой сопрано

        СИСТЕМА

        состояние компьютера
        информация о системе
        что грузит компьютер

        ПАМЯТЬ

        запомни ...
        забудь программу ...
        """
        )
