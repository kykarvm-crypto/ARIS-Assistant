from tkinter import filedialog


class LibraryCommands:


    def __init__(self, db):

        self.db = db


    def add_library(self):

        path = filedialog.askdirectory(
            title="Выберите библиотеку"
        )

        if not path:

            return "Отменено"


        name = path.split("\\")[-1]


        self.db.save_library(
            name,
            path
        )


        return (
            f"Библиотека добавлена:\n{name}"
        )