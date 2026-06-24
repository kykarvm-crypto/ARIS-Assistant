import os
from pathlib import Path


class FileIndexer:

    def __init__(self, db):

        self.db = db


    def build_index(self):

        self.db.clear_file_index()

        libraries = self.db.get_libraries()

        count = 0

        for library_name, library_path in libraries:

            for root, dirs, files in os.walk(
                library_path
            ):

                try:

                    for file in files:

                        path = os.path.join(
                            root,
                            file
                        )

                        self.db.save_file_index(
                            file,
                            path
                        )

                        count += 1

                except:
                    pass

        return (
            f"Проиндексировано файлов: {count}"
        )
