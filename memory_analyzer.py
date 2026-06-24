class MemoryAnalyzer:


    def __init__(self, ai):

        self.ai = ai



    def analyze(self, text):


        ignore_words = [

            "привет",
            "здравствуй",
            "спасибо",
            "открой",
            "запусти"

        ]


        low = text.lower()


        for word in ignore_words:

            if word in low:

                return {
                    "save": False,
                    "fact": None
                }



        prompt = f"""
Определи, нужно ли запомнить эту информацию.

Сообщение пользователя:
{text}

Если это личная информация пользователя, ответь:
SAVE: да
FACT: информация

Если не нужно:
SAVE: нет
"""


        result = self.ai.generate(
            prompt
        )



        if "SAVE: да" in result:


            fact = result.split(
                "FACT:"
            )[-1].strip()


            return {

                "save": True,

                "fact": fact

            }



        return {

            "save": False,

            "fact": None

        }