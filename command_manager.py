class CommandManager:


    def __init__(self, ai, system):

        self.ai = ai
        self.system = system



    def execute(self, text):

        command = text.lower()



        # Калькулятор

        if "калькулятор" in command:

            return self.system.open_program(
                "калькулятор"
            )



        # Блокнот

        if "блокнот" in command:

            return self.system.open_program(
                "блокнот"
            )



        # Проводник

        if "проводник" in command:

            return self.system.open_program(
                "проводник"
            )



        return None