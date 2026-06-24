import os
import subprocess
import webbrowser
from pathlib import Path


class SystemCommands:


    def open_program(self, name):

        programs = {

            "калькулятор":
                "calc.exe",

            "блокнот":
                "notepad.exe",

            "проводник":
                "explorer.exe"

        }


        if name.lower() in programs:

            subprocess.Popen(
                programs[name.lower()]
            )

            return f"Открываю {name}"


        return "Не знаю такую программу"



    def open_site(self, url):


        if not url.startswith("http"):

            url = "https://" + url


        webbrowser.open(url)


        return f"Открываю {url}"



    def create_file(self, filename, text=""):


        path = Path(filename)


        path.write_text(
            text,
            encoding="utf-8"
        )


        return f"Файл {filename} создан"



    def find_file(self, filename, start="C:\\Users"):


        results = []


        for root, dirs, files in os.walk(start):


            if filename.lower() in [
                f.lower()
                for f in files
            ]:

                results.append(
                    os.path.join(root, filename)
                )


            if len(results) >= 5:

                break



        if results:

            return "\n".join(results)


        return "Файл не найден"
    
    def open_windows_tool(self, name):


        tools = {

            "диспетчер задач":
                "taskmgr",

            "параметры":
                "start ms-settings:",

            "панель управления":
                "control",

            "проводник":
                "explorer",

            "командная строка":
                "cmd",

            "повершелл":
                "powershell",

            "реестр":
                "regedit",

            "службы":
                "services.msc",

            "диспетчер устройств":
                "devmgmt.msc",

            "управление дисками":
                "diskmgmt.msc",

            "просмотр событий":
                "eventvwr",

            "планировщик задач":
                "taskschd.msc",

            "монитор ресурсов":
                "resmon",

            "сведения о системе":
                "msinfo32",

            "защитник windows":
                "windowsdefender:"
        }   

        if name not in tools:

            return None

        cmd = tools[name]

        try:

            if cmd.startswith("start "):

                os.system(cmd)

            else:

                subprocess.Popen(cmd)

            return f"Открываю {name}"

        except Exception as e:

            return str(e)
        
    def open_windows_folder(self, name):

        import os
        from pathlib import Path


        folders = {

            "загрузки":
                Path.home() / "Downloads",

            "папка загрузки":
                Path.home() / "Downloads",

            "документы":
                Path.home() / "Documents",

            "папка документы":
                Path.home() / "Documents",

            "рабочий стол":
                Path.home() / "Desktop",

            "папка рабочий стол":
                Path.home() / "Desktop",

            "музыка":
                Path.home() / "Music",

            "видео":
                Path.home() / "Videos",

            "изображения":
                Path.home() / "Pictures"

        }


        if name in folders:

            path = folders[name]


            if path.exists():

                os.startfile(path)

                return f"Открываю {name}"


        return None

    def screenshot(self):

        import pyautogui

        from pathlib import Path

        from datetime import datetime


        desktop = Path.home() / "Desktop"

        aris_folder = desktop / "ARIS"

        screenshots_folder = (
            aris_folder / "Screenshots"
        )


        screenshots_folder.mkdir(
            parents=True,
            exist_ok=True
        )


        filename = (
            datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )
            + ".png"
        )


        path = screenshots_folder / filename


        pyautogui.screenshot(
            str(path)
        )


        return (
            f"Скриншот сохранён:\n{path}"
        )
    
    def lock_pc(self):

        import ctypes

        ctypes.windll.user32.LockWorkStation()

        return "Компьютер заблокирован"
    
    def sleep_pc(self):

        import os

        os.system(
            "rundll32.exe powrprof.dll,SetSuspendState 0,1,0"
        )

        return "Перевожу компьютер в спящий режим"

    def restart_pc(self):

        import os

        os.system(
            "shutdown /r /t 0"
        )

        return "Перезагружаю компьютер"

    def shutdown_pc(self):

        import os

        os.system(
            "shutdown /s /t 0"
        )

        return "Выключаю компьютер"
    
    def open_screenshots_folder(self):

        from pathlib import Path
        import os


        folder = (
            Path.home()
            / "Desktop"
            / "ARIS"
            / "Screenshots"
        )


        folder.mkdir(
            parents=True,
            exist_ok=True
        )


        os.startfile(folder)


        return "Открываю папку со скриншотами"
    
    def open_last_screenshot(self):

        from pathlib import Path
        import os


        folder = (
            Path.home()
            / "Desktop"
            / "ARIS"
            / "Screenshots"
        )


        if not folder.exists():

            return "Папка скриншотов не найдена"


        screenshots = list(
            folder.glob("*.png")
        )


        if not screenshots:

            return "Скриншотов пока нет"


        latest = max(
            screenshots,
            key=lambda x: x.stat().st_mtime
        )


        os.startfile(latest)


        return f"Открываю последний скриншот:\n{latest.name}"
    
    def clear_recycle_bin(self):


        import subprocess

        try:

            subprocess.run(
                [
                    "powershell",
                    "-Command",
                    "Clear-RecycleBin -Force"
                ],
                capture_output=True,
                text=True
            )

            return "Корзина очищена"

        except Exception as e:

            return f"Ошибка очистки корзины: {e}"

