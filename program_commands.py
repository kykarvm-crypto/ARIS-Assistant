import os
import subprocess
from pathlib import Path
from core.database import Database
from tkinter import filedialog

class ProgramCommands:

    def __init__(self):

        self.db = Database()


    def find_program(self, name):

        name = name.lower()

        special_programs = {

            "word": "WINWORD.EXE",
            "ворд": "WINWORD.EXE",
            "майкрософт ворд": "WINWORD.EXE",

            "excel": "EXCEL.EXE",
            "эксель": "EXCEL.EXE",

            "powerpoint": "POWERPNT.EXE",
            "поверпоинт": "POWERPNT.EXE",

            "telegram": "Telegram.exe",
            "телеграм": "Telegram.exe",
            "телегу": "Telegram.exe",

            "vscode": "Code.exe",
            "visual studio code": "Code.exe",
            "код": "Code.exe",

            "steam": "steam.exe",
            "стим": "steam.exe",

            "obs": "obs64.exe",
            "обс": "obs64.exe"
        }


        if name in special_programs:

            target = special_programs[name]

        else:

            target = None

        if name == "obs":

            obs_path = r"C:\Program Files (x86)\obs-studio\bin\64bit\obs64.exe"

            if os.path.exists(obs_path):
                return obs_path

        exact_matches = []
        partial_matches = []
        priority_matches = []

        search_places = [

            Path.home() / "AppData/Roaming/Microsoft/Windows/Start Menu/Programs",

            Path("C:/ProgramData/Microsoft/Windows/Start Menu/Programs"),

            Path.home() / "AppData/Roaming/Telegram Desktop",

            Path("C:/Program Files"),

            Path("C:/Program Files (x86)")

        ]

        if target:

            for place in search_places:

                if not place.exists():
                    continue

                for root, dirs, files in os.walk(place):

                    for file in files:

                        if file.lower() == target.lower():

                            return os.path.join(
                                root,
                                file
                            )

        for place in search_places:

            if not place.exists():
                continue

            for root, dirs, files in os.walk(place):

                for file in files:

                    if not file.endswith(".exe"):
                        continue


                    filename = file.lower()

                    full_path = os.path.join(
                        root,
                        file
                    )


                    # главный exe (обычно совпадает с названием)
                    if filename == f"{name}.exe":

                        priority_matches.append(full_path)


                    # exe с 64 в названии
                    elif (
                        name in filename
                            and (
                            "64" in filename
                            or "x64" in filename
                            )
                    ):

                        priority_matches.append(full_path)


                    elif name in filename:

                        partial_matches.append(full_path)

        if priority_matches:

            return priority_matches[0]


        if exact_matches:

            return exact_matches[0]


        if partial_matches:
            return partial_matches[0]

        return None

    def open_program(self, name):

        cached = self.db.get_program(
            name.lower()
        )

        if cached:

            path = cached[0]

            if os.path.exists(path):

                subprocess.Popen(
                    path,
                    cwd=os.path.dirname(path)
                )

                return (
                    f"Открываю {name}"
                    "\n(из кэша)"
                )



        path = self.find_program(name)



        if path:

            self.db.save_program(
                name.lower(),
                path
            )

            subprocess.Popen(
                path,
                cwd=os.path.dirname(path)
            )

            return (
                f"Открываю {name}"
                f"\nПуть: {path}"
            )



        learn = self.learn_program(
            name
        )

        return (
            f"Не нашёл программу.\n{learn}"
        )

    
    def close_program(self, name):

        processes = {

            "steam": "steam.exe",
            "discord": "discord.exe",
            "chrome": "chrome.exe",
            "telegram": "telegram.exe",
            "vscode": "code.exe"

        }

        process = processes.get(
            name.lower()
        )

        if not process:

            return (
                f"Не знаю процесс для {name}"
            )

        try:

            subprocess.run(
                [
                    "taskkill",
                    "/F",
                    "/IM",
                    process
                ],
                capture_output=True
            )

            return f"Закрываю {name}"

        except Exception as e:

            return f"Ошибка: {e}"
        
    def known_programs(self):

        self.db.cursor.execute(
            """
            SELECT name
            FROM programs
            ORDER BY name
            """
        )

        rows = self.db.cursor.fetchall()

        if not rows:

            return "База программ пуста"

        text = "Известные программы:\n\n"

        for row in rows:

            text += f"• {row[0]}\n"

        return text
    
    def forget_program(self, name):

        self.db.delete_program(name)

        return f"Забыл программу {name}"
    
    def learn_program(self, name):


        file_path = filedialog.askopenfilename(
            title="Выберите программу",
            filetypes=[
                ("Executable files", "*.exe")
            ]
        )

        if not file_path:

            return "Выбор отменён"

        self.db.save_program(
            name,
            file_path
        )

        return (
            f"Запомнил программу '{name}'"
        )
