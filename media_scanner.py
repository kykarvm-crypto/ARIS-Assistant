import os
from pathlib import Path


VIDEO_EXTENSIONS = (
    ".mkv",
    ".mp4",
    ".avi",
    ".mov",
    ".wmv"
)


class MediaScanner:


    def __init__(self, db):

        self.db = db


    def scan_series(self):

        self.db.clear_media(
            "series"
        )

        drives = []

        for letter in "CDEFGHIJKLMNOPQRSTUVWXYZ":

            drive = f"{letter}:\\"

            if os.path.exists(drive):

                drives.append(drive)

        found = 0

        video_exts = (
            ".mkv",
            ".mp4",
            ".avi",
            ".ts",
            ".mov",
            ".wmv"
        )

        for drive in drives:

            for root, dirs, files in os.walk(drive):

                try:

                    video_count = 0

                    for file in files:

                        low = file.lower()

                        if low.endswith(video_exts):

                            video_count += 1

                    if video_count >= 3:

                        title = os.path.basename(root)

                        self.db.save_media(
                            title,
                            root,
                            "series"
                        )

                        found += 1

                except:
                    pass

        return f"Найдено сериалов: {found}"
