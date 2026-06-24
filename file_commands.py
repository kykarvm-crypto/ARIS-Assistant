import os
import subprocess
from pathlib import Path



class FileCommands:


    def find_file(self, name):


        results = []


        start = Path.home()


        for root, dirs, files in os.walk(start):


            for file in files:


                if name.lower() in file.lower():

                    results.append(
                        os.path.join(root,file)
                    )


            if len(results) >= 5:

                break



        if results:


            folder = os.path.dirname(results[0])


            os.startfile(folder)


            return (
                "Нашёл:\n\n"
                +
                "\n".join(results)
            )



        return "Файл не найден"



    def open_file(self, path):


        if os.path.exists(path):


            os.startfile(path)


            return "Открываю файл"



        return "Файл не найден"



    def create_file(self, name):


        desktop = Path.home() / "Desktop"

        path = desktop / name


        path.write_text(
            "",
            encoding="utf-8"
        )


        return f"Создал файл {name}"
    
    def delete_file(self, name):

        result = self.find_file_path(name)

        if not result:

            return "Файл не найден"

        os.remove(result)

        return f"Удалил файл {name}"



    def rename_file(self, old_name, new_name):

        result = self.find_file_path(old_name)

        if not result:

            return "Файл не найден"

        new_path = os.path.join(
            os.path.dirname(result),
            new_name
        )

        os.rename(
            result,
            new_path
        )

        return f"Переименовал {old_name} в {new_name}"



    def move_file(self, filename, folder_name):

        file_path = self.find_file_path(
            filename
        )

        if not file_path:

            return "Файл не найден"


        folder_path = self.find_folder_path(
            folder_name
        )

        if not folder_path:

            return "Папка не найдена"


        import shutil

        shutil.move(
            file_path,
            folder_path
        )

        return (
            f"Переместил {filename} "
            f"в {folder_name}"
        )



    def find_file_path(self, name):

        start = Path.home()

        for root, dirs, files in os.walk(start):

            for file in files:

                if name.lower() in file.lower():

                    return os.path.join(
                        root,
                        file
                    )

        return None
    

    def create_folder(self, name):

        desktop = Path.home() / "Desktop"

        path = desktop / name

        path.mkdir(
            exist_ok=True
        )

        return f"Создал папку {name}"



    def open_folder(self, name):

        folders = {

            "рабочий стол":
                Path.home() / "Desktop",

            "документы":
                Path.home() / "Documents",

            "загрузки":
                Path.home() / "Downloads"

        }

        if name.lower() in folders:

            os.startfile(
                folders[name.lower()]
            )

            return f"Открываю {name}"


        start = Path.home()

        for root, dirs, files in os.walk(start):

            for folder in dirs:

                if name.lower() == folder.lower():

                    path = os.path.join(
                        root,
                        folder
                    )

                    os.startfile(path)

                    return f"Открываю папку {folder}"


        return "Папка не найдена"
    
    def find_folder_path(self, name):

        folders = {

            "рабочий стол":
                Path.home() / "Desktop",

            "документы":
                Path.home() / "Documents",

            "загрузки":
                Path.home() / "Downloads"

        }

        if name.lower() in folders:

            return str(
                folders[name.lower()]
            )


        start = Path.home()

        for root, dirs, files in os.walk(start):

            for folder in dirs:

                if name.lower() == folder.lower():

                    return os.path.join(
                        root,
                        folder
                    )

        return None