import json


class MemoryAnalyzer:


    def __init__(self, ollama):

        self.ai = ollama



    def analyze(self, message):


        prompt = f"""
Ты анализатор памяти пользователя.

Определи, есть ли в сообщении важный факт о пользователе.

Запоминай только:
- имя
- интересы
- навыки
- проекты
- предпочтения
- важные привычки


Сообщение:

{message}


Ответь строго JSON:

{{
"save": true или false,
"fact": "текст факта"
}}

Если сохранять нечего:

{{
"save": false,
"fact": ""
}}
"""


        try:

            result = self.ai.generate(prompt)


            start = result.find("{")
            end = result.rfind("}") + 1


            data = json.loads(
                result[start:end]
            )


            return data


        except Exception:


            return {
                "save": False,
                "fact": ""
            }