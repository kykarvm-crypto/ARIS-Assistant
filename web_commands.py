import webbrowser


class WebCommands:


    def open_site(self, name):

        sites = {

            "ютуб": "https://youtube.com",
            "youtube": "https://youtube.com",

            "гугл": "https://google.com",
            "google": "https://google.com",

            "чатгпт": "https://chat.openai.com",
            "chatgpt": "https://chat.openai.com",

            "github": "https://github.com",
            "гитхаб": "https://github.com"

        }


        if name in sites:

            webbrowser.open(
                sites[name]
            )

            return f"Открываю {name}"


        return None