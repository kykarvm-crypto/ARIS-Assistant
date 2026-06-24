class MemoryManager:


    def __init__(self, database):

        self.db = database



    def add_memory(self, fact):

        if not fact:
            return


        self.db.save_memory(
            fact
        )



    def get_context(self):


        memories = self.db.get_memories()


        if not memories:

            return ""


        text = "Известная информация о пользователе:\n"


        for memory in memories:

            text += f"- {memory[0]}\n"


        return text