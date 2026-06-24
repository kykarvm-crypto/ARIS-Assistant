import os

from tkinter import filedialog


class AliasCommands:


    def __init__(self, db):

        self.db = db


    def save_alias(self, alias, path):

        self.db.save_alias(
            alias,
            path
        )

        return (
            f"Запомнил '{alias}'"
        )


    def open_alias(self, alias):

        result = self.db.get_alias(
            alias
        )

        if not result:

            return None

        path = result[0]

        if os.path.exists(path):

            os.startfile(path)

            return (
                f"Открываю {alias}"
            )

        return (
            "Путь больше не существует"
        )
    
    def add_series_alias(self, alias):

        folder = filedialog.askdirectory(
            title="Выберите папку сериала"
        )

        if not folder:

            return "Выбор отменён"

        self.db.save_alias(
            alias,
            folder
        )

        return (
            f"Сериал '{alias}' сохранён"
        )